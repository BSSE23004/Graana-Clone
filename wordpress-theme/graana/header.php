<!doctype html>
<html <?php language_attributes(); ?>>
<head>
    <meta charset="<?php bloginfo('charset'); ?>">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="skip-link" href="#main-content"><?php esc_html_e('Skip to content', 'graana-local'); ?></a>
<header class="site-header">
    <div class="site-header__inner">
        <a class="brand" href="<?php echo esc_url(home_url('/')); ?>" aria-label="Graana home">
            <span class="brand__mark" aria-hidden="true">G</span><span class="brand__name">Graana<span>.com</span></span>
        </a>
        <nav class="primary-nav" aria-label="<?php esc_attr_e('Primary navigation', 'graana-local'); ?>">
            <a href="<?php echo esc_url(graana_shop_url()); ?>">Buy</a>
            <a href="<?php echo esc_url(add_query_arg(['s' => 'Lahore', 'post_type' => 'product'], home_url('/'))); ?>">Rent</a>
            <a href="#contact">Sell</a>
            <a href="#featured">Invest</a>
            <a href="#popular-cities">Graana Finder</a>
        </nav>
        <div class="site-header__actions">
            <form class="header-search" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>">
                <label class="screen-reader-text" for="header-property-search">Search properties</label>
                <input id="header-property-search" type="search" name="s" value="<?php echo esc_attr(get_search_query()); ?>" placeholder="Search city or area…" autocomplete="off">
                <input type="hidden" name="post_type" value="product">
                <button type="submit" aria-label="Search properties"><span aria-hidden="true">⌕</span></button>
            </form>
            <a class="login-link" href="<?php echo esc_url(wp_login_url()); ?>">Login / Register</a>
        </div>
        <details class="mobile-nav">
            <summary aria-label="Open navigation"><span aria-hidden="true">☰</span></summary>
            <nav aria-label="Mobile navigation">
                <a href="<?php echo esc_url(graana_shop_url()); ?>">Buy</a>
                <a href="#popular-cities">Rent</a>
                <a href="#contact">Sell</a>
                <a href="#featured">Invest</a>
            </nav>
        </details>
    </div>
</header>
