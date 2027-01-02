<?php
// Self-check for mu-plugins/lunaci-assistant.php with WordPress and the Claude API stubbed.
// Run: php scripts/test-assistant-plugin.php   (exit 0 = all checks pass)

define( 'ABSPATH', '/' );
define( 'LUNACI_ANTHROPIC_API_KEY', 'test-key' );
define( 'MINUTE_IN_SECONDS', 60 );
define( 'HOUR_IN_SECONDS', 3600 );
define( 'DAY_IN_SECONDS', 86400 );
ini_set( 'error_log', '/dev/null' );

$mode  = 'on';
$store = array();
$page  = 'product';
$lang  = 'en_US';
$sent  = null;
$api   = array( 200, '{}' );

class WP_REST_Response { function __construct( public $data, public $status ) {} }
class Fake_Request { function __construct( public $m ) {} function get_param( $k ) { return $this->m; } }
class Fake_Product {
	function get_id() { return 329; }
	function get_name() { return 'LUNACI Lipstick'; }
	function get_price() { return '33'; }
	function is_in_stock() { return true; }
	function get_attribute( $n ) { return '01 Nude Blush, 02 Nude Pink'; }
	function get_description() { return '<ul><li>Matte finish</li><li>Comfortable</li></ul>'; }
}
function add_action() {}
function do_action() {}
function apply_filters( $h, $v ) { return 999; }
function get_option( $k, $d = false ) { return $GLOBALS['mode']; }
define( 'DB_NAME', 'test' );
$GLOBALS['wpdb'] = new class() {
	public $free = '1';
	public $held = 0;
	function prepare( $q, ...$a ) { return $q; }
	function get_var( $q ) { $this->held += (int) $this->free; return $this->free; }
	function query( $q ) { --$this->held; }
};
function get_transient( $k ) { return $GLOBALS['store'][ $k ] ?? false; }
function set_transient( $k, $v, $t ) { $GLOBALS['store'][ $k ] = $v; }
function wc_get_products( $a ) { return array( new Fake_Product() ); }
function get_permalink( $id ) { return 999 === $id ? 'https://lunacibarcelona.com/es/producto/pintalabios/' : 'https://lunacibarcelona.com/product/lipstick/'; }
function get_the_title( $id ) { return 'Pintalabios'; }
function get_post_field( $f, $id ) { return 759 === $id ? '<p>5 to 8 business days</p>' : '<p>within 14 days</p>'; }
function strip_shortcodes( $s ) { return $s; }
function wp_strip_all_tags( $s ) { return strip_tags( preg_replace( '@<(script|style)[^>]*?>.*?</\1>@si', '', $s ) ); }
function wp_json_encode( $v, $f = 0 ) { return json_encode( $v, $f ); }
function wp_remote_post( $u, $a ) { $GLOBALS['sent'] = array( $u, $a, json_decode( $a['body'], true ) ); return $GLOBALS['api']; }
function is_wp_error( $r ) { return null === $r; }
function wp_remote_retrieve_response_code( $r ) { return $r[0]; }
function wp_remote_retrieve_body( $r ) { return $r[1]; }
function home_url( $p ) { return 'https://lunacibarcelona.com' . $p; }
function rest_url( $p ) { return ( $GLOBALS['base'] ?? 'https://lunacibarcelona.com/wp-json/' ) . $p; }
function add_query_arg( $k, $v, $u ) { return "$u?$k=$v"; }
function get_locale() { return $GLOBALS['lang']; }
function is_front_page() { return 'home' === $GLOBALS['page']; }
function is_cart() { return 'cart' === $GLOBALS['page']; }
function is_checkout() { return 'checkout' === $GLOBALS['page']; }
function esc_html( $s ) { return htmlspecialchars( $s, ENT_QUOTES ); }
function esc_attr( $s ) { return esc_html( $s ); }
function esc_url( $s ) { return esc_html( $s ); }

require __DIR__ . '/../mu-plugins/lunaci-assistant.php';

$failed = 0;
function check( $name, $ok ) {
	global $failed;
	echo ( $ok ? 'PASS  ' : 'FAIL  ' ) . "$name\n";
	$failed += $ok ? 0 : 1;
}
function ask( $messages ) { return lunaci_as_handle( new Fake_Request( $messages ) ); }
function shown() { ob_start(); lunaci_as_render(); return ob_get_clean(); }
function say( $role, $text ) { return array( 'role' => $role, 'content' => $text ); }
$hi   = array( say( 'user', 'Hello' ) );
$good = array( 200, '{"stop_reason":"end_turn","content":[{"type":"thinking","thinking":""},{"type":"text","text":" In 5 to 8 business days. "}]}' );

// A normal question.
$api = $good;
$r   = ask( $hi );
check( 'reply is the text block only', 200 === $r->status && 'In 5 to 8 business days.' === $r->data['reply'] );
$system = $sent[2]['system'][0]['text'];
check( 'prompt carries catalogue, ES link and policies', str_contains( $system, 'LUNACI Lipstick | 33 EUR | in stock' ) && str_contains( $system, 'Pintalabios | https://lunacibarcelona.com/es/producto/pintalabios/' ) && str_contains( $system, 'Matte finish Comfortable' ) && str_contains( $system, '5 to 8 business days' ) && str_contains( $system, 'within 14 days' ) );
check( 'key goes in the header, never in the body', 'test-key' === $sent[1]['headers']['x-api-key'] && ! str_contains( $sent[1]['body'], 'test-key' ) );

// Conversations that must be refused before any paid call.
$bad = array(
	'not a list'             => 'Hello',
	'empty'                  => array(),
	'keyed array'            => array( 'a' => say( 'user', 'x' ) ),
	'system role'            => array( say( 'system', 'x' ) ),
	'ends with assistant'    => array( say( 'user', 'x' ), say( 'assistant', 'y' ) ),
	'two visitor turns'      => array( say( 'user', 'x' ), say( 'user', 'y' ), say( 'user', 'z' ) ),
	'blank'                  => array( say( 'user', '  ' ) ),
	'content blocks'         => array( array( 'role' => 'user', 'content' => array( array( 'type' => 'text', 'text' => 'x' ) ) ) ),
	'strings'                => array( 'x' ),
	'too long'               => array( say( 'user', str_repeat( 'é', 1001 ) ) ),
	'too many turns'         => array_map( fn( $i ) => say( $i % 2 ? 'assistant' : 'user', 'x' ), range( 0, 12 ) ),
);
foreach ( $bad as $name => $messages ) {
	$sent = null;
	check( "rejected: $name", 400 === ask( $messages )->status && null === $sent );
}
check( 'accepted: 1000 characters, 11 turns', 200 === ask( array( say( 'user', str_repeat( 'é', 1000 ) ) ) )->status && 200 === ask( array_slice( $bad['too many turns'], 0, 11 ) )->status );

// API failures give a clean error, not a blank or raw reply.
foreach ( array( 'refusal' => array( 200, '{"stop_reason":"refusal","content":[{"type":"text","text":"x"}]}' ), 'overloaded' => array( 529, '{"error":{"type":"overloaded_error","message":"m"}}' ), 'not JSON' => array( 200, '<html>' ), 'no connection' => null ) as $name => $api ) {
	$r = ask( $hi );
	check( "API $name -> 502", 502 === $r->status && array( 'error' => 'unavailable' ) === $r->data );
}
$api = $good;

// Limits.
$store = array();
$codes = array_map( fn() => ask( $hi )->status, range( 0, LUNACI_AS_IP_LIMIT ) );
check( 'per-visitor limit', 429 === array_pop( $codes ) && array( 200 ) === array_values( array_unique( $codes ) ) );
$store = array( 'lunaci_as_day_' . gmdate( 'Ymd' ) => LUNACI_AS_DAY_LIMIT );
$sent  = null;
check( 'daily site limit', 429 === ask( $hi )->status && null === $sent );
check( 'counter lock always released', 0 === $GLOBALS['wpdb']->held );
$store = array();
$GLOBALS['wpdb']->free = '0';
check( 'no lock: refused without an API call', 429 === ask( $hi )->status && null === $sent );
$GLOBALS['wpdb']->free = '1';
$store = array();

// Where it shows, and the mode switch (page and endpoint must agree).
check( 'on: shown on a product page', str_contains( shown(), 'Ask LUNACI' ) );
foreach ( array( 'home', 'cart', 'checkout' ) as $page ) { check( "not shown: $page", '' === shown() ); }
$page = 'product';
$lang = 'es_ES';
check( 'Spanish copy', str_contains( shown(), 'Pregunta a LUNACI' ) );
$lang = 'en_US';
$mode = 'off';
check( 'off: hidden and endpoint closed', '' === shown() && 404 === ask( $hi )->status );
$mode = 'test';
check( 'test, visitor: hidden and endpoint closed', '' === shown() && 404 === ask( $hi )->status );
$_GET['lunaci_perf'] = '1';
check( 'test, ?lunaci_perf=1: works and passes the flag on', str_contains( shown(), 'assistant?lunaci_perf=1' ) && 200 === ask( $hi )->status );

// Brand rules.
$mode = 'on';
check( 'gold is never a fill', ! preg_match( '/background[^;}]*(#D4AF37|212,175,55)/i', shown() ) );
$copy = implode( ' ', array_merge( lunaci_as_copy( false ), lunaci_as_copy( true ) ) );
check( 'no forbidden words or exclamation marks', ! preg_match( '/flawless|perfect|\bfix|hide|transform|best|[!¡]/iu', $copy ) );

echo $failed ? "RESULT: $failed FAILED\n" : "RESULT: ALL CHECKS PASSED\n";
exit( $failed ? 1 : 0 );
