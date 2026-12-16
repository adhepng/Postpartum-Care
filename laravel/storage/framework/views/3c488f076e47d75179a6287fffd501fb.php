<?php $__env->startSection('title', 'Beranda — Postpartum Care'); ?>

<?php $__env->startPush('styles'); ?>
  <link rel="stylesheet" href="<?php echo e(asset('css/dashboard.css')); ?>">
<?php $__env->stopPush(); ?>

<?php $__env->startSection('content'); ?>
<main class="main-content">
    <section class="tab-view active">
      <!-- Hero Welcome Banner -->
      <div class="hero-banner">
        <div class="hero-left">
          <div class="hero-badge"><i class="fa-solid fa-spa" aria-hidden="true"></i> Ruang Aman &amp; Hangat Ibu Baru
          </div>
          <h1 class="hero-title" id="hero-greeting">Halo, Ibu Rani!</h1>
          <p class="hero-phase" id="hero-phase">Hari ke-12 Masa Pascapersalinan (Fase Adaptasi Awal)</p>
          <p class="hero-text">
            Setiap hari membawa perubahan dan tantangan baru. Luangkan beberapa menit untuk memeluk diri sendiri,
            menarik napas panjang, dan mendengarkan kebutuhan tubuh serta hatimu.
          </p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="mood.html">
              <i class="fa-solid fa-wand-magic-sparkles" aria-hidden="true"></i> Catat Mood
            </a>
            <a class="btn btn-outline" href="journal.html">
              <i class="fa-solid fa-book-open" aria-hidden="true"></i> Tulis Jurnal
            </a>
            <a class="btn btn-outline" href="relaxation.html">
              <i class="fa-solid fa-headphones" aria-hidden="true"></i> Relaksasi
            </a>
          </div>
          <div class="disclaimer-badge">
            <span>Platform ini dirancang sebagai pendamping emosional &amp; kesejahteraan diri, <strong>bukan pengganti
                konsultasi atau diagnosis medis profesional</strong>.</span>
          </div>
        </div>
        <div class="hero-right">
          <div class="daily-quote-card">
            <span class="quote-mark">“</span>
            <p class="quote-text">Merawat diri sendiri bukanlah tindakan egois; ibu yang sejahtera adalah hadiah terbaik
              untuk si kecil.</p>
            <span class="quote-author">— Catatan Kebaikan Diri</span>
          </div>
        </div>
      </div>

      <!-- Quick Action Cards (3 Kolom) -->
      <h2 class="section-title">Aktivitas Hari Ini</h2>
      <div class="quick-grid">
        <!-- Card 1: Mood Check-In -->
        <div class="feature-card mood-card">
          <div class="card-header">
            <span class="card-icon-badge pink-badge"><i class="fa-solid fa-wand-magic-sparkles"
                aria-hidden="true"></i></span>
            <span class="card-status-badge alert-badge" id="dash-mood-status">Belum Diisi Hari Ini</span>
          </div>
          <h3 class="card-title">Mood Check-In</h3>
          <p class="card-desc">Pantau ritme perasaanmu secara berkala untuk mengenali perubahan emosi dan kebutuhan
            jeda.</p>
          <div class="card-preview" id="dash-mood-preview">
            <div class="mood-chips-mini" id="dash-mood-faces"></div>
          </div>
          <a class="btn btn-primary btn-block" href="mood.html">
            Catat Suasana Hati Sekarang <i class="fa-solid fa-arrow-right" aria-hidden="true"></i>
          </a>
        </div>

        <!-- Card 2: Micro-Relaxation -->
        <div class="feature-card relax-card">
          <div class="card-header">
            <span class="card-icon-badge warm-badge"><i class="fa-solid fa-headphones" aria-hidden="true"></i></span>
            <span class="card-status-badge ok-badge">Audio 3 Menit</span>
          </div>
          <h3 class="card-title">Micro-Relaxation</h3>
          <p class="card-desc">Latihan pernapasan terpandu untuk meredakan kaku otot bahu dan menenangkan overthinking.
          </p>
          <div class="card-preview">
            <div class="mini-player">
              <span class="pulse-dot"></span>
              <span class="mini-player-text">Pernapasan Tenang Ibu (03:00)</span>
            </div>
          </div>
          <a class="btn btn-secondary btn-block" href="relaxation.html">
            <i class="fa-solid fa-play" aria-hidden="true"></i> Putar Relaksasi Singkat
          </a>
        </div>

        <!-- Card 3: Daily Journal -->
        <div class="feature-card journal-card">
          <div class="card-header">
            <span class="card-icon-badge sunset-badge"><i class="fa-solid fa-book-open" aria-hidden="true"></i></span>
            <span class="card-status-badge ok-badge">Privat &amp; Aman</span>
          </div>
          <h3 class="card-title">Daily Journal</h3>
          <p class="card-desc">Tuliskan segala hal yang sedang membebani pikiran atau momen bahagia yang ingin Ibu
            syukuri.</p>
          <div class="card-preview">
            <p class="preview-snippet">"Hari ini terasa panjang, tapi melihat si kecil tersenyum membuat..."</p>
          </div>
          <a class="btn btn-outline btn-block" href="journal.html">Tulis Jurnal Harian</a>
        </div>
      </div>

      <!-- Articles Section -->
      <div class="section-row">
        <div class="section-heading">
          <h2 class="section-title">Panduan Edukasi Terpercaya Sesuai Fase</h2>
          <p class="section-sub">Informasi terverifikasi mengenai pemulihan fisik dan kesehatan mental di minggu ke-2
            pascasalin.</p>
        </div>
        <a class="btn-text" href="edukasi.html">Lihat Semua Artikel <i class="fa-solid fa-arrow-right"
            aria-hidden="true"></i></a>
      </div>

      <div class="article-grid-3" id="home-articles">
        <div class="article-card" onclick="openArticleModal(0)">
          <div class="article-thumb" style="background: linear-gradient(135deg, #FBD9E5, #F283AF);">
            <span class="article-category">Kesehatan Mental</span>
          </div>
          <div class="article-body">
            <div class="article-meta"><i class="fa-regular fa-clock" aria-hidden="true"></i> 4 mnt baca • dr. Sarah
              Anindya, Sp.OG</div>
            <h3 class="article-title">Mengenali Baby Blues vs Depresi Pascapersalinan (PPD)</h3>
            <p class="article-snippet">Kapan tangisan emosional di minggu awal merupakan proses adaptasi normal, dan
              kapan memerlukan konsultasi profesional?</p>
            <span class="read-more">Baca Panduan Lengkap <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span>
          </div>
        </div>

        <div class="article-card" onclick="openArticleModal(1)">
          <div class="article-thumb" style="background: linear-gradient(135deg, #F3CC97, #FBD9E5);">
            <span class="article-category">Pemulihan Fisik</span>
          </div>
          <div class="article-body">
            <div class="article-meta"><i class="fa-regular fa-clock" aria-hidden="true"></i> 5 mnt baca • Bidan Nurul
              Aisyah</div>
            <h3 class="article-title">Panduan Merawat Luka Jahitan Caesar &amp; Normal di Rumah</h3>
            <p class="article-snippet">Tips menjaga higiene area luka, posisi tidur yang mengurangi rasa nyeri, serta
              tanda bahaya infeksi yang patut diwaspadai.</p>
            <span class="read-more">Baca Panduan Lengkap <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span>
          </div>
        </div>

        <div class="article-card" onclick="openArticleModal(2)">
          <div class="article-thumb" style="background: linear-gradient(135deg, #FBD9E5, #FBF4EB);">
            <span class="article-category">Perawatan Diri</span>
          </div>
          <div class="article-body">
            <div class="article-meta"><i class="fa-regular fa-clock" aria-hidden="true"></i> 3 mnt baca • Rina Kusuma,
              M.Psi.</div>
            <h3 class="article-title">Mengatasi Rasa Bersalah Ketika Merasa Kewalahan &amp; Butuh Jeda</h3>
            <p class="article-snippet">Membedah fenomena overthinking ibu baru dan bagaimana mengajak pasangan terlibat
              tanpa merasa menjadi beban.</p>
            <span class="read-more">Baca Panduan Lengkap <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span>
          </div>
        </div>
      </div>

      <!-- Professional Directory Banner -->
      <div class="pro-banner">
        <div class="pro-banner-content">
          <div class="pro-banner-badge">Layanan Dukungan Terpercaya</div>
          <h3 class="pro-banner-title">Butuh Teman Berbagi Cerita atau Bantuan Medis?</h3>
          <p class="pro-banner-desc">Jangan ragu menjangkau psikolog klinis, bidan, dan konselor laktasi kami yang
            berpengalaman mendampingi ibu pascapersalinan.</p>
        </div>
        <a class="btn btn-primary" href="bantuan.html">
          Lihat Direktori &amp; Jadwalkan Sesi <i class="fa-solid fa-arrow-right" aria-hidden="true"></i>
        </a>
      </div>
    </section>
  </main>
<?php $__env->stopSection(); ?>

<?php $__env->startPush('scripts'); ?>
  <script src="<?php echo e(asset('js/beranda.js')); ?>"></script>
<?php $__env->stopPush(); ?>

<?php echo $__env->make('layouts.base', array_diff_key(get_defined_vars(), ['__data' => 1, '__path' => 1]))->render(); ?><?php /**PATH C:\Users\Adheey\Documents\Postpartum\laravel\resources\views/beranda.blade.php ENDPATH**/ ?>