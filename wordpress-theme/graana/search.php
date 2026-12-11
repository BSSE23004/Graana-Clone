<?php
get_header();
$query = get_search_query();
?>
<main id="main-content" class="listing-page section-shell">
    <div class="breadcrumb"><a href="<?php echo esc_url(home_url('/')); ?>">Home</a><span aria-hidden="true">›</span><span>Search</span></div>
    <header class="listing-header"><div><p class="eyebrow">PROPERTY SEARCH</p><h1>Homes in <span class="search-term"><?php echo esc_html($query); ?></span></h1><p>Explore properties matching your search across Pakistan.</p></div>
        <form class="listing-search" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>"><label class="screen-reader-text" for="search-again">Search again</label><input id="search-again" type="search" name="s" value="<?php echo esc_attr($query); ?>" placeholder="Search by city or area…" required><input type="hidden" name="post_type" value="product"><button type="submit" class="button button--primary">Search</button></form>
    </header>
    <nav class="category-pills" aria-label="Property categories"><a href="<?php echo esc_url(add_query_arg(['s' => $query, 'post_type' => 'product'], home_url('/'))); ?>">All property types</a><a href="<?php echo esc_url(add_query_arg(['s' => $query, 'post_type' => 'product', 'product_cat' => 'houses'], home_url('/'))); ?>">Houses</a><a href="<?php echo esc_url(add_query_arg(['s' => $query, 'post_type' => 'product', 'product_cat' => 'apartments'], home_url('/'))); ?>">Apartments</a><a href="<?php echo esc_url(add_query_arg(['s' => $query, 'post_type' => 'product', 'product_cat' => 'residential-plots'], home_url('/'))); ?>">Plots</a></nav>
    <?php if (have_posts()) : ?>
        <div class="listing-meta"><span><?php echo esc_html((string) $wp_query->found_posts); ?> matching properties</span><span>Search term: <?php echo esc_html($query); ?></span></div>
        <div class="property-grid property-grid--listing"><?php while (have_posts()) : the_post(); graana_product_card(get_the_ID()); endwhile; ?></div>
        <nav class="pagination" aria-label="Search result pages"><?php the_posts_pagination(['mid_size' => 1, 'prev_text' => '← Previous', 'next_text' => 'Next →']); ?></nav>
    <?php else : ?><div class="empty-state"><h2>No matching properties</h2><p>Try a city such as Lahore or Islamabad.</p><a class="button button--primary" href="<?php echo esc_url(graana_shop_url()); ?>">View all properties</a></div><?php endif; ?>
</main>
<?php get_footer(); ?>
