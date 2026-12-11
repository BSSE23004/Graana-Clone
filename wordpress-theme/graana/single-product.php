<?php
get_header();
while (have_posts()) :
    the_post();
    $product = wc_get_product(get_the_ID());
    $product_id = get_the_ID();
    $location = graana_product_meta($product_id, '_location', 'Pakistan');
    $area = graana_product_meta($product_id, '_area', '');
    $bedrooms = graana_product_meta($product_id, '_bedrooms', '');
    $bathrooms = graana_product_meta($product_id, '_bathrooms', '');
    $deal_type = graana_product_meta($product_id, '_deal_type', 'For Sale');
?>
<main id="main-content" class="single-property section-shell">
    <div class="breadcrumb"><a href="<?php echo esc_url(home_url('/')); ?>">Home</a><span aria-hidden="true">›</span><a href="<?php echo esc_url(graana_shop_url()); ?>">Properties</a><span aria-hidden="true">›</span><span><?php echo esc_html(get_the_title()); ?></span></div>
    <div class="single-property__gallery"><img src="<?php echo esc_url(graana_product_image_url($product_id)); ?>" alt="<?php echo esc_attr(get_the_title() . ' in ' . $location); ?>" width="1000" height="660"><span class="property-card__badge"><?php echo esc_html($deal_type); ?></span><span class="gallery-count">Property listing · <?php echo esc_html($location); ?></span></div>
    <div class="single-property__layout">
        <article class="single-property__content">
            <p class="eyebrow">GRAANA PROPERTY LISTING</p><h1><?php echo esc_html(get_the_title()); ?></h1><p class="single-property__location"><span aria-hidden="true">⌖</span> <?php echo esc_html($location); ?></p>
            <ul class="single-property__facts" aria-label="Property details">
                <?php if ($bedrooms !== '') : ?><li><strong><?php echo esc_html($bedrooms); ?></strong><span>Bedrooms</span></li><?php endif; ?>
                <?php if ($bathrooms !== '') : ?><li><strong><?php echo esc_html($bathrooms); ?></strong><span>Bathrooms</span></li><?php endif; ?>
                <?php if ($area !== '') : ?><li><strong><?php echo esc_html($area); ?></strong><span>Area</span></li><?php endif; ?>
            </ul>
            <section class="property-description"><h2>About this property</h2><?php the_content(); ?></section>
            <div class="property-categories"><span>Property type</span><?php echo wp_kses_post(wc_get_product_category_list($product_id, ', ')); ?></div>
        </article>
        <aside class="inquiry-card"><p class="eyebrow">ASK ABOUT THIS PROPERTY</p><h2>Interested in this listing?</h2><p>Contact our team for more details about this property.</p><p class="inquiry-card__price"><?php echo wp_kses_post($product ? $product->get_price_html() : ''); ?></p><a class="button button--primary button--wide" href="mailto:hello@graana.local?subject=<?php echo rawurlencode('Property inquiry: ' . get_the_title()); ?>">Request information <span aria-hidden="true">→</span></a><p class="inquiry-card__note">A local demo listing. No payment is collected.</p></aside>
    </div>
    <?php $related = graana_get_products(['limit' => 3, 'exclude' => [$product_id]]); if ($related) : ?>
    <section class="section-block related-properties"><div class="section-heading"><div><p class="eyebrow">KEEP EXPLORING</p><h2>More properties to discover</h2></div><a class="text-link" href="<?php echo esc_url(graana_shop_url()); ?>">View all <span aria-hidden="true">→</span></a></div><div class="property-grid"><?php foreach ($related as $related_id) { graana_product_card((int) $related_id); } ?></div></section>
    <?php endif; ?>
</main>
<?php endwhile; get_footer(); ?>
