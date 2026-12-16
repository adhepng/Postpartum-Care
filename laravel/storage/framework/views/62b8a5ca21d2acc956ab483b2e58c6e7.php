<?php $__env->startSection('title', 'Edukasi — Postpartum Care'); ?>

<?php $__env->startPush('styles'); ?>
  <link rel="stylesheet" href="<?php echo e(asset('css/dashboard.css')); ?>">
<?php $__env->stopPush(); ?>

<?php $__env->startSection('content'); ?>
<main class="main-content">
    <section id="tab-edukasi" class="tab-view active">
      <div class="page-header">
        <h1 class="page-title">Pusat Informasi &amp; Edukasi Pascapersalinan</h1>
        <p class="page-subtitle">Kumpulan artikel berbasis bukti medis dan literatur kesehatan perinatal yang disajikan
          dengan bahasa empatik dan mudah dipahami.</p>
      </div>

      <!-- Search & Filters -->
      <div class="filter-bar">
        <div class="search-input-wrapper">
          <span class="search-icon"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i></span>
          <input type="text" id="article-search-input" class="search-input"
            placeholder="Cari topik artikel (contoh: baby blues, luka jahitan, asi, overthinking)..."
            onkeyup="filterArticles()">
        </div>
        <div class="category-pills" id="article-category-pills">
          <button class="cat-pill active" data-cat="all" onclick="filterCategory(this, 'all')">Semua Kategori</button>
          <button class="cat-pill" data-cat="Mental" onclick="filterCategory(this, 'Mental')">Kesehatan Mental</button>
          <button class="cat-pill" data-cat="Fisik" onclick="filterCategory(this, 'Fisik')">Pemulihan Fisik</button>
          <button class="cat-pill" data-cat="Laktasi" onclick="filterCategory(this, 'Laktasi')">Menyusui &amp;
            Bayi</button>
          <button class="cat-pill" data-cat="Nutrisi" onclick="filterCategory(this, 'Nutrisi')">Perawatan Diri &amp;
            Nutrisi</button>
        </div>
      </div>

      <!-- Article Grid -->
      <div class="articles-grid-all" id="articles-container"></div>
    </section>
  </main>
<?php $__env->stopSection(); ?>

<?php $__env->startPush('scripts'); ?>
  <script src="<?php echo e(asset('js/edukasi.js')); ?>"></script>
<?php $__env->stopPush(); ?>

<?php echo $__env->make('layouts.base', array_diff_key(get_defined_vars(), ['__data' => 1, '__path' => 1]))->render(); ?><?php /**PATH C:\Users\Adheey\Documents\Postpartum\laravel\resources\views\edukasi.blade.php ENDPATH**/ ?>