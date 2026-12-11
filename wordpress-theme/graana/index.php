<?php get_header(); ?>
<main id="main-content" class="listing-page section-shell">
    <?php if (have_posts()) : while (have_posts()) : the_post(); ?>
        <article class="post-card"><p class="eyebrow">GRAANA JOURNAL</p><h1><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h1><?php the_excerpt(); ?></article>
    <?php endwhile; the_posts_pagination(); else : ?><div class="empty-state"><h1>Nothing here yet</h1><a class="button button--primary" href="<?php echo esc_url(home_url('/')); ?>">Return home</a></div><?php endif; ?>
</main>
<?php get_footer(); ?>
