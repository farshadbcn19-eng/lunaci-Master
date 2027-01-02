<?php
// Self-check for assets/luna-import/privacy-ai-section.php with WordPress stubbed.
// Run: php scripts/test-privacy-ai-section.php   (exit 0 = all checks pass)
// The script under test exits, so each run is its own process; posts live in a JSON file.

$dir   = getenv( 'PAS_DIR' );
if ( $dir ) {
	$posts = json_decode( file_get_contents( "$dir/posts.json" ), true );
	function get_option() { return getenv( 'PAS_GUARD' ); }
	function lunaci_seo_es_post_guard_blocks() {}
	function kses_remove_filters() {}
	function clean_post_cache() {}
	function wp_date( $f ) { return gmdate( $f, 1798900000 ); } // 2 January 2027
	function wp_slash( $v ) { return array_map( fn( $x ) => is_string( $x ) ? addslashes( $x ) : $x, $v ); }
	function wp_json_encode( $v ) { return json_encode( $v ); }
	function wp_strip_all_tags( $s ) { return strip_tags( $s ); }
	function is_wp_error() { return false; }
	function get_post( $id ) { global $posts; return (object) array( 'post_content' => $posts[ $id ], 'post_status' => 'publish', 'post_name' => "p$id" ); }
	function wp_update_post( $p ) {
		global $posts, $dir;
		$posts[ $p['ID'] ] = stripslashes( $p['post_content'] );
		if ( 3 === $p['ID'] && getenv( 'PAS_WPML' ) ) { $posts[3] .= '<!-- changed by another plugin -->'; }
		file_put_contents( "$dir/posts.json", json_encode( $posts ) );
		return $p['ID'];
	}
	require __DIR__ . '/../assets/luna-import/privacy-ai-section.php';
	exit;
}

$dir = sys_get_temp_dir() . '/pas-' . getmypid();
mkdir( $dir );
function page( $updated, $titles ) {
	$h = "<!-- wp:paragraph -->\n<p><strong>$updated</strong> 1 August 2026</p>\n<!-- /wp:paragraph -->\n\n";
	foreach ( $titles as $i => $t ) {
		$h .= "<!-- wp:heading -->\n<h2 class=\"wp-block-heading\">" . ( $i + 1 ) . ". $t</h2>\n<!-- /wp:heading -->\n\n<!-- wp:paragraph -->\n<p>Text “{$t}” \\ 9. Security</p>\n<!-- /wp:paragraph -->\n\n";
	}
	return $h;
}
$seven = array( 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'Cookies' );
$start = array(
	3   => page( 'Last updated:', array_merge( $seven, array( 'Security', 'Changes to This Policy', 'Contact' ) ) ),
	769 => page( 'Última actualización:', array_merge( $seven, array( 'Seguridad', 'Cambios en esta Política', 'Contacto' ) ) ),
);
function set( $posts ) { global $dir; file_put_contents( "$dir/posts.json", json_encode( $posts ) ); }
function now() { global $dir; return json_decode( file_get_contents( "$dir/posts.json" ), true ); }
function run( $mode, $env = '' ) {
	global $dir;
	exec( "PAS_GUARD=on $env PAS_DIR=$dir LUNACI_BACKUP_DIR=$dir LUNACI_MODE=$mode php " . escapeshellarg( __FILE__ ) . ' 2>&1', $out, $code );
	return array( $code, implode( "\n", $out ) );
}
$failed = 0;
function check( $name, $ok, $out = '' ) {
	global $failed;
	echo ( $ok ? 'PASS  ' : 'FAIL  ' ) . $name . ( $ok ? '' : "\n$out" ) . "\n";
	$failed += $ok ? 0 : 1;
}

set( $start );
list( $c, $o ) = run( 'dry-run' );
check( 'dry-run passes and writes nothing', 0 === $c && now() === $start, $o );
list( $c, $o ) = run( 'dry-run', 'PAS_GUARD=off' );
check( 'stops when the Spanish page guard is off', 1 === $c && str_contains( $o, 'ABORT' ), $o );
list( $c, $o ) = run( 'apply', 'PAS_WPML=1' );
check( 'a page not saved as planned: reported as failed', 1 === $c && str_contains( $o, 'APPLY FAILED' ), $o );
set( $start );
list( $c, $o ) = run( 'apply' );
$done = now();
check( 'apply succeeds', 0 === $c, $o );
check( 'dates', str_contains( $done[3], '</strong> 2 January 2027</p>' ) && str_contains( $done[769], '</strong> 2 de enero de 2027</p>' ) );
// Undo the three intended edits by hand: what is left must be the original, byte for byte.
foreach ( array( 3 => array( '2 January 2027', 'Security', 'Changes to This Policy', 'Contact' ), 769 => array( '2 de enero de 2027', 'Seguridad', 'Cambios en esta Política', 'Contacto' ) ) as $id => $t ) {
	$undo = preg_replace( '/<!-- wp:heading -->\n<h2[^>]*>9\. .*?(?=<!-- wp:heading -->\n<h2[^>]*>10\. )/s', '', $done[ $id ] );
	$undo = str_replace( array( $t[0], ">10. $t[1]<", ">11. $t[2]<", ">12. $t[3]<" ), array( '1 August 2026', ">9. $t[1]<", ">10. $t[2]<", ">11. $t[3]<" ), $undo );
	check( "post $id: nothing else changed", $undo === $start[ $id ] );
}
list( $c, $o ) = run( 'apply' );
check( 'second apply refused', 1 === $c && now() === $done, $o );
set( array( 769 => $done[769] . 'edit' ) + $done );
list( $c, $o ) = run( 'rollback' );
check( 'rollback refused after a later edit', 1 === $c && now()[3] === $done[3], $o );
set( $done );
list( $c, $o ) = run( 'rollback' );
check( 'rollback restores both pages exactly', 0 === $c && now() === $start, $o );
set( array( 3 => str_replace( '10. Changes', '10. Other', $start[3] ) ) + $start );
list( $c, $o ) = run( 'apply' );
check( 'unexpected page structure refused', 1 === $c && str_contains( $o, 'not built as expected' ), $o );

array_map( 'unlink', glob( "$dir/*" ) );
rmdir( $dir );
echo $failed ? "RESULT: $failed FAILED\n" : "RESULT: ALL CHECKS PASSED\n";
exit( $failed ? 1 : 0 );
