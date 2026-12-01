<?php
/**
 * Plugin Name: BrightClean Backend Console
 * Description: Adds an administrator-only WordPress menu that opens the local BrightClean backend console.
 * Version: 0.1.0
 * Author: Easiio
 * License: GPL-2.0-or-later
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Return the deployment-controlled console URL.
 *
 * Define BRIGHTCLEAN_BACKEND_CONSOLE_URL in wp-config.php to override the
 * classroom loopback default. Keep the console private and authenticated.
 */
function brightclean_backend_console_url() {
	$default_url = 'http://127.0.0.1:8200/';
	$url         = defined( 'BRIGHTCLEAN_BACKEND_CONSOLE_URL' )
		? BRIGHTCLEAN_BACKEND_CONSOLE_URL
		: $default_url;

	return apply_filters( 'brightclean_backend_console_url', $url );
}

/** Register the administrator-only menu. */
function brightclean_backend_console_menu() {
	add_menu_page(
		__( 'BrightClean Console', 'brightclean-backend-console' ),
		__( 'BrightClean', 'brightclean-backend-console' ),
		'manage_options',
		'brightclean-backend-console',
		'brightclean_backend_console_page',
		'dashicons-admin-tools',
		58
	);
}
add_action( 'admin_menu', 'brightclean_backend_console_menu' );

/** Render the embedded console. */
function brightclean_backend_console_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( esc_html__( 'You do not have permission to access this page.', 'brightclean-backend-console' ) );
	}

	$console_url = esc_url( brightclean_backend_console_url() );
	?>
	<div class="wrap brightclean-console-wrap">
		<h1><?php echo esc_html__( 'BrightClean Backend Console', 'brightclean-backend-console' ); ?></h1>
		<p class="description">
			<?php echo esc_html__( 'The BrightClean local backend must be running. Sign in inside the console when prompted.', 'brightclean-backend-console' ); ?>
			<a href="<?php echo $console_url; ?>" target="_blank" rel="noopener noreferrer"><?php echo esc_html__( 'Open in a new tab', 'brightclean-backend-console' ); ?></a>
		</p>
		<div class="brightclean-console-frame">
			<iframe
				title="<?php echo esc_attr__( 'BrightClean Backend Console', 'brightclean-backend-console' ); ?>"
				src="<?php echo $console_url; ?>"
				referrerpolicy="no-referrer"
				sandbox="allow-forms allow-modals allow-same-origin allow-scripts allow-downloads"
			></iframe>
		</div>
	</div>
	<style>
		.brightclean-console-wrap { margin-right: 20px; }
		.brightclean-console-wrap .description { margin: 0 0 12px; }
		.brightclean-console-wrap .description a { margin-left: 8px; }
		.brightclean-console-frame {
			background: #fff;
			border: 1px solid #c3c4c7;
			border-radius: 8px;
			box-shadow: 0 1px 3px rgba(0,0,0,.08);
			height: calc(100vh - 150px);
			min-height: 620px;
			overflow: hidden;
		}
		.brightclean-console-frame iframe { border: 0; height: 100%; width: 100%; }
	</style>
	<?php
}
