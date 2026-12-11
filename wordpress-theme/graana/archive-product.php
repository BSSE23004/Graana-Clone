<?php
get_header();
$term = get_queried_object();
$heading = is_a($term, 'WP_Term') ? $term->name : 'Properties for sale and rent';
$description = is_a($term, 'WP_Term') ? term_description($term) : 'Browse houses, apartments, plots and commercial properties across Pakistan.';
?>
<main id="main-content" class="listing-page section-shell">
    <div class="breadcrumb"><a href="<?php echo esc_url(home_url('/')); ?>">Home</a><span aria-hidden="true">›</span><span><?php echo esc_html($heading); ?></span></div>
    <header class="listing-header"><div><p class="eyebrow">GRAANA PROPERTY COLLECTION</p><h1><?php echo esc_html($heading); ?></h1><p><?php echo wp_kses_post($description ?: 'Explore verified-style property listings from our local catalog.'); ?></p></div>
        <form class="listing-search" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>"><label class="screen-reader-text" for="listing-search">Search listings</label><input id="listing-search" type="search" name="s" placeholder="Search by city or area…" required><input type="hidden" name="post_type" value="product"><button type="submit" class="button button--primary">Search</button></form>
    </header>
    <nav class="category-pills" aria-label="Property categories">
        <a class="<?php echo is_shop() ? 'is-active' : ''; ?>" href="<?php echo esc_url(graana_shop_url()); ?>">All properties</a>
        <?php foreach (get_terms(['taxonomy' => 'product_cat', 'hide_empty' => false]) as $category) : if ($category->slug === 'uncategorized') { continue; } ?>
            <a class="<?php echo is_tax('product_cat', $category->slug) ? 'is-active' : ''; ?>" href="<?php echo esc_url(get_term_link($category)); ?>"><?php echo esc_html($category->name); ?></a>
        <?php endforeach; ?>
    </nav>
    <?php if (have_posts()) : ?>
        <div class="listing-meta"><span><?php echo esc_html((string) $wp_query->found_posts); ?> properties</span><span>Prices shown in PKR</span></div>
        <div class="property-grid property-grid--listing"><?php while (have_posts()) : the_post(); graana_product_card(get_the_ID()); endwhile; ?></div>
        <nav class="pagination" aria-label="Property pages"><?php the_posts_pagination(['mid_size' => 1, 'prev_text' => '← Previous', 'next_text' => 'Next →']); ?></nav>
    <?php else : ?><div class="empty-state"><h2>No properties found</h2><p>Try another city or browse all available listings.</p><a class="button button--primary" href="<?php echo esc_url(graana_shop_url()); ?>">View all properties</a></div><?php endif; ?>
</main>
<?php get_footer(); ?>
