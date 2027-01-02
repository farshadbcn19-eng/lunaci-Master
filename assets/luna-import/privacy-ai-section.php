<?php
/**
 * Adds section 9 "AI Assistant" / "Asistente de IA" to the Privacy Policy,
 * EN (post 3) and ES (post 769), renumbers the three sections after it and
 * updates the "last updated" date. Nothing else on the pages changes.
 *
 * dry-run  - checks both pages and prints the new section; nothing written
 * apply    - writes the backup JSON, saves EN then ES, verifies both; puts
 *            both back if either is not exactly as planned
 * rollback - restores both pages from $LUNACI_BACKUP_DIR/privacy-ai-section.json,
 *            only if nobody has edited them since
 *
 * Needs lunaci-seo.php item 12 on: saving the English page can make WPML
 * rebuild the Spanish one in English.
 */
$mode = getenv( 'LUNACI_MODE' );
$dir  = (string) getenv( 'LUNACI_BACKUP_DIR' );
if ( ! in_array( $mode, array( 'dry-run', 'apply', 'rollback' ), true ) || ! $dir ) {
	echo "ABORT: set LUNACI_MODE (dry-run|apply|rollback) and LUNACI_BACKUP_DIR\n";
	exit( 1 );
}
if ( ! function_exists( 'lunaci_seo_es_post_guard_blocks' ) || 'on' !== get_option( 'lunaci_es_post_guard', 'off' ) ) {
	echo "ABORT: the Spanish page guard (lunaci_es_post_guard) is not on; run deploy-es-legal-guard.yml first\n";
	exit( 1 );
}
$file      = rtrim( $dir, '/' ) . '/privacy-ai-section.json';
$mail      = '<a href="mailto:info@lunacibarcelona.com">info@lunacibarcelona.com</a>';
$es_months = array( 1 => 'enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre' );

$pages = array(
	3   => array(
		'title'   => 'AI Assistant',
		'updated' => 'Last updated:',
		'date'    => wp_date( 'j' ) . ' ' . gmdate( 'F', strtotime( wp_date( 'Y-m-01' ) . ' UTC' ) ) . ' ' . wp_date( 'Y' ),
		'after'   => array( 9 => 'Security', 10 => 'Changes to This Policy', 11 => 'Contact' ),
		'text'    => array(
			'Our website offers an optional assistant that uses artificial intelligence to answer questions about our products, shipping and returns. Its replies are generated automatically and may contain mistakes. It makes no decisions about you and has no access to your orders or account.',
			'<strong>What is processed.</strong> The messages you write and the replies you receive. Please do not include personal, payment or health details. To prevent misuse, we also keep a coded form of your IP address, which is usually deleted within about a day of your last message. It is not sent to the AI provider.',
			'<strong>Purpose and legal basis.</strong> Answering your questions and protecting the service from misuse — Legitimate interest.',
			'<strong>Who receives it.</strong> Our provider, Anthropic Ireland, Limited, processes the messages on our behalf and may not use them to train its models. Where data is transferred outside the EEA, Standard Contractual Clauses apply.',
			'<strong>How long it is kept.</strong> We do not store conversations on our website. Anthropic deletes messages within 30 days, unless the law requires longer or a message is flagged under its usage policy, in which case it may be kept for up to 2 years.',
			"If you prefer not to use the assistant, you can write to us at $mail. Your rights are described in section 7.",
		),
	),
	769 => array(
		'title'   => 'Asistente de IA',
		'updated' => 'Última actualización:',
		'date'    => wp_date( 'j' ) . ' de ' . $es_months[ (int) wp_date( 'n' ) ] . ' de ' . wp_date( 'Y' ),
		'after'   => array( 9 => 'Seguridad', 10 => 'Cambios en esta Política', 11 => 'Contacto' ),
		'text'    => array(
			'Nuestro sitio web ofrece un asistente opcional que utiliza inteligencia artificial para responder preguntas sobre nuestros productos, envíos y devoluciones. Sus respuestas se generan automáticamente y pueden contener errores. No toma decisiones sobre ti ni tiene acceso a tus pedidos o a tu cuenta.',
			'<strong>Qué datos se tratan.</strong> Los mensajes que escribes y las respuestas que recibes. No incluyas datos personales, de pago ni de salud. Para evitar usos indebidos, conservamos también una forma codificada de tu dirección IP, que normalmente se elimina en el plazo aproximado de un día desde tu último mensaje. Este dato no se envía al proveedor de IA.',
			'<strong>Finalidad y base legal.</strong> Responder a tus preguntas y proteger el servicio frente a usos indebidos — Interés legítimo.',
			'<strong>Quién los recibe.</strong> Nuestro proveedor, Anthropic Ireland, Limited, trata los mensajes por cuenta nuestra y no puede utilizarlos para entrenar sus modelos. Cuando los datos se transfieren fuera del EEE, se aplican las Cláusulas Contractuales Tipo.',
			'<strong>Cuánto tiempo se conservan.</strong> No almacenamos las conversaciones en nuestro sitio web. Anthropic elimina los mensajes en un plazo de 30 días, salvo que la ley exija un plazo mayor o que un mensaje se marque conforme a su política de uso, en cuyo caso puede conservarse hasta 2 años.',
			"Si prefieres no utilizar el asistente, puedes escribirnos a $mail. Tus derechos se describen en la sección 7.",
		),
	),
);

// WordPress would otherwise filter the HTML of a save made without a logged-in user.
kses_remove_filters();
$save = function ( $id, $content ) {
	$r = wp_update_post( wp_slash( array( 'ID' => $id, 'post_content' => $content ) ), true );
	clean_post_cache( $id );
	return ! is_wp_error( $r ) && get_post( $id )->post_content === $content;
};

if ( 'rollback' === $mode ) {
	$b = json_decode( (string) file_get_contents( $file ), true );
	if ( ! is_array( $b ) || array_keys( $b ) !== array_keys( $pages ) ) {
		echo "ABORT: backup unreadable: $file\n";
		exit( 1 );
	}
	foreach ( $b as $id => $c ) {
		if ( ! in_array( get_post( $id )->post_content, array( $c['old'], $c['new'] ), true ) ) {
			echo "ABORT: post $id was edited after the apply; nothing restored\n";
			exit( 1 );
		}
	}
	$ok = true;
	foreach ( $b as $id => $c ) {
		$ok = $save( $id, $c['old'] ) && $ok;
	}
	foreach ( $b as $id => $c ) { // again at the end: one save can touch the other page
		$ok = get_post( $id )->post_content === $c['old'] && $ok;
	}
	echo $ok ? "ROLLBACK OK\n" : "ROLLBACK FAILED: check posts 3 and 769\n";
	exit( $ok ? 0 : 1 );
}

$plan = array();
foreach ( $pages as $id => $p ) {
	$post = get_post( $id );
	$old  = $post ? $post->post_content : '';
	if ( ! $post || 'publish' !== $post->post_status || str_contains( $old, $p['title'] ) ) {
		echo "ABORT: post $id is missing, not published, or already has the section\n";
		exit( 1 );
	}
	$section = "<!-- wp:heading -->\n<h2 class=\"wp-block-heading\">9. {$p['title']}</h2>\n<!-- /wp:heading -->\n\n";
	foreach ( $p['text'] as $text ) {
		$section .= "<!-- wp:paragraph -->\n<p>$text</p>\n<!-- /wp:paragraph -->\n\n";
	}
	$new   = $old;
	$count = 0;
	foreach ( $p['after'] as $n => $title ) {
		$new    = preg_replace_callback(
			'/(<!-- wp:heading[^>]*-->\s*<h2[^>]*>)' . $n . '\. ' . preg_quote( $title, '/' ) . '(?=<\/h2>)/u',
			fn( $m ) => ( 9 === $n ? $section : '' ) . $m[1] . ( $n + 1 ) . '. ' . $title,
			$new,
			-1,
			$c
		);
		$count += $c;
	}
	$new = preg_replace_callback(
		'/(' . preg_quote( $p['updated'], '/' ) . '<\/strong>\s*)[^<]+/u',
		fn( $m ) => $m[1] . $p['date'],
		$new,
		-1,
		$dates
	);
	preg_match_all( '/<h2[^>]*>(\d+)\. /', $new, $numbers );
	if ( 3 !== $count || 1 !== $dates || array_map( 'intval', $numbers[1] ) !== range( 1, 12 ) ) {
		echo "ABORT: post $id is not built as expected (headings $count/3, dates $dates/1, numbers " . implode( ',', $numbers[1] ) . ")\n";
		exit( 1 );
	}
	$plan[ $id ] = array( 'old' => $old, 'new' => $new );
	echo "--- post $id /{$post->post_name}/ | {$p['updated']} {$p['date']} | " . strlen( $old ) . ' -> ' . strlen( $new ) . " bytes\n";
	echo wp_strip_all_tags( $section ) . "\n";
}
if ( 'dry-run' === $mode ) {
	echo "DRY-RUN OK: nothing written\n";
	exit( 0 );
}

if ( ! file_put_contents( $file, wp_json_encode( $plan ) ) ) {
	echo "ABORT: cannot write backup $file\n";
	exit( 1 );
}
echo "backup: $file\n";
$ok = true;
foreach ( $plan as $id => $c ) {
	$ok = $save( $id, $c['new'] ) && $ok;
}
foreach ( $plan as $id => $c ) { // again at the end: one save can touch the other page
	$ok = get_post( $id )->post_content === $c['new'] && $ok;
}
if ( ! $ok ) {
	$back = true;
	foreach ( $plan as $id => $c ) {
		$back = $save( $id, $c['old'] ) && $back;
	}
	echo 'APPLY FAILED: ' . ( $back ? "both pages put back\n" : "pages NOT fully put back, restore from $file\n" );
	exit( 1 );
}
echo "APPLY OK: posts 3 and 769 updated\n";
