<?php
/** Class 5 Local SEO + GEO browser-local classroom workspace. */
if ( ! defined( 'ABSPATH' ) ) { exit; }

function brightclean_local_seo_geo_evidence() {
	$site_name = sanitize_text_field( get_bloginfo( 'name' ) );
	$site_url  = esc_url_raw( home_url( '/' ) );
	return array(
		'meta' => array( 'fixture' => true, 'label' => 'Bounded WordPress/site snapshot plus deterministic BrightClean fixtures', 'version' => 1 ),
		'identity' => array( 'name' => $site_name ? $site_name : 'BrightClean', 'siteUrl' => $site_url, 'city' => 'San Jose', 'region' => 'CA' ),
		'claims' => array(
			array( 'id' => 'identity-name', 'kind' => 'identity', 'value' => $site_name ? $site_name : 'BrightClean', 'status' => 'confirmed', 'source' => 'Current WordPress site title' ),
			array( 'id' => 'service-home', 'kind' => 'service', 'value' => 'Home cleaning', 'status' => 'confirmed', 'source' => 'Deterministic labeled BrightClean fixture' ),
			array( 'id' => 'service-office', 'kind' => 'service', 'value' => 'Office cleaning by request', 'status' => 'confirmed', 'source' => 'Deterministic labeled BrightClean fixture' ),
			array( 'id' => 'area-san-jose', 'kind' => 'area', 'value' => 'San Jose', 'status' => 'confirmed', 'source' => 'Deterministic labeled BrightClean fixture' ),
			array( 'id' => 'area-santa-clara', 'kind' => 'area', 'value' => 'Santa Clara', 'status' => 'unconfirmed', 'source' => 'No published evidence' ),
			array( 'id' => 'pricing-demo', 'kind' => 'pricing', 'value' => 'Homepage demo pricing', 'status' => 'demo_unverified', 'source' => 'Homepage demo content' ),
			array( 'id' => 'reviews-demo', 'kind' => 'rating', 'value' => 'Homepage demo reviews', 'status' => 'demo_unverified', 'source' => 'Homepage demo content' ),
			array( 'id' => 'availability-demo', 'kind' => 'hours', 'value' => 'Homepage demo availability', 'status' => 'demo_unverified', 'source' => 'Homepage demo content' ),
		),
	);
}

function brightclean_local_seo_geo_assets( $hook ) {
	if ( 'toplevel_page_brightclean-local-seo-geo' !== $hook ) { return; }
	$base = plugin_dir_url( dirname( __FILE__ ) );
	wp_enqueue_style( 'brightclean-local-seo-geo', $base . 'assets/css/local-seo-geo.css', array(), '1.1.0' );
	wp_enqueue_script( 'brightclean-local-seo-geo-engine', $base . 'assets/js/local-seo-geo-engine.js', array(), '1.1.0', true );
	wp_enqueue_script( 'brightclean-local-seo-geo', $base . 'assets/js/local-seo-geo.js', array( 'brightclean-local-seo-geo-engine' ), '1.1.0', true );
	$config = array( 'storageKey' => 'brightcleanLocalSeoGeo:v1:user-' . get_current_user_id(), 'evidence' => brightclean_local_seo_geo_evidence() );
	wp_add_inline_script( 'brightclean-local-seo-geo-engine', 'window.BrightCleanLocalSeoGeoConfig=' . wp_json_encode( $config ) . ';', 'before' );
}
add_action( 'admin_enqueue_scripts', 'brightclean_local_seo_geo_assets' );

function brightclean_local_seo_geo_page() {
	if ( ! current_user_can( 'manage_options' ) ) { wp_die( esc_html__( 'You do not have permission to access this page.', 'brightclean-backend-console' ) ); }
	?>
	<div class="wrap bc-lsg" data-bc-lsg>
		<header class="bc-lsg-hero"><h1><?php echo esc_html__( 'BrightClean Local SEO & GEO', 'brightclean-backend-console' ); ?></h1><p><?php echo esc_html__( 'Eight evidence-first, browser-local slices for a fictional classroom demonstration.', 'brightclean-backend-console' ); ?></p></header>
		<p class="bc-lsg-banner"><strong><?php echo esc_html__( 'Classroom boundary:', 'brightclean-backend-console' ); ?></strong> <?php echo esc_html__( 'No fetch/XHR, external writes, publishing, live keyword metrics, or ranking promises. Homepage demo pricing, reviews, and availability are unverified.', 'brightclean-backend-console' ); ?></p>
		<div class="bc-lsg-actions"><button class="button button-primary" type="button" data-action="sample">Load fictional sample</button><button class="button" type="button" data-action="reset">Reset classroom data</button><span data-save-status>Unsaved browser-local session</span></div>
		<div class="bc-lsg-grid">
			<section class="bc-lsg-card" data-slice="1"><h2>1. Business Identity Audit</h2><p>Compare each claim with its evidence status: confirmed, unconfirmed, or demo/unverified.</p><button class="button" data-run="audit" type="button">Run evidence audit</button><div class="bc-lsg-output" data-output="audit" aria-live="polite"></div></section>
			<section class="bc-lsg-card" data-slice="2"><h2>2. Local Keyword &amp; Intent Map</h2><p>Evidence-based UPDATE / CREATE / MERGE / AVOID guidance. No fake search volume or difficulty.</p><button class="button" data-run="keywords" type="button">Build intent map</button><div class="bc-lsg-output" data-output="keywords"></div></section>
			<section class="bc-lsg-card" data-slice="3"><h2>3. Service &amp; Location Coverage</h2><p>Unconfirmed areas never receive a location-page recommendation.</p><button class="button" data-run="coverage" type="button">Check coverage</button><div class="bc-lsg-output" data-output="coverage"></div></section>
			<section class="bc-lsg-card" data-slice="4"><h2>4. GEO Answer Readiness</h2><label>Ask an evidence question<input type="text" data-geo-question value="What services are offered?"></label><button class="button" data-run="answer" type="button">Answer with citations</button><div class="bc-lsg-output" data-output="answer"></div></section>
			<section class="bc-lsg-card" data-slice="5"><h2>5. FAQ Builder</h2><label>Question<input data-faq-question value="Do you clean offices?"></label><label>Answer<textarea data-faq-answer>Office cleaning by request.</textarea></label><button class="button" data-run="faq" type="button">Build exact preview</button><label><input type="checkbox" data-faq-approve disabled> I reviewed and approve this exact preview.</label><div class="bc-lsg-output" data-output="faq"></div></section>
			<section class="bc-lsg-card" data-slice="6"><h2>6. GBP Assistant</h2><p>Google Business Profile draft — preview only; never published or written externally.</p><textarea data-gbp-text>BrightClean offers home cleaning in San Jose.</textarea><button class="button" data-run="gbp" type="button">Build GBP preview</button><div class="bc-lsg-output" data-output="gbp"></div></section>
			<section class="bc-lsg-card" data-slice="7"><h2>7. Citation &amp; JSON-LD Checker</h2><p>Evidence-only schema excludes unsupported ratings, address, hours, and coordinates.</p><button class="button" data-run="schema" type="button">Check citations &amp; preview JSON-LD</button><div class="bc-lsg-output" data-output="schema"></div></section>
			<section class="bc-lsg-card" data-slice="8"><h2>8. AI-search Simulator &amp; Readiness Scorecard</h2><p>Deterministic classroom simulation. The transparent readiness score is explicitly not a ranking prediction.</p><button class="button" data-run="simulate" type="button">Run deterministic simulation</button><div class="bc-lsg-output" data-output="simulate"></div></section>
		</div>
	</div>
	<?php
}
