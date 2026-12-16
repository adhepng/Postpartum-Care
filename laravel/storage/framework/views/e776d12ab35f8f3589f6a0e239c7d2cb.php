<!DOCTYPE html>
<html lang="id">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title><?php echo $__env->yieldContent('title', 'Postpartum Care'); ?></title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link
    href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;1,600&display=swap"
    rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
  <link rel="stylesheet" href="<?php echo e(asset('css/global.css')); ?>">
  <?php echo $__env->yieldPushContent('styles'); ?>
  <meta name="csrf-token" content="<?php echo e(csrf_token()); ?>">
  <script>
    window.__AUTH_USER__ = <?php echo json_encode(auth()->user()?->frontendPayload(), 15, 512) ?>;
  </script>
</head>

<body>
  <div id="app-header"></div>

  <?php echo $__env->yieldContent('content'); ?>

  <script src="<?php echo e(asset('js/data.js')); ?>"></script>
  <script src="<?php echo e(asset('js/icons.js')); ?>"></script>
  <script src="<?php echo e(asset('js/common.js')); ?>"></script>
  <?php echo $__env->yieldPushContent('scripts'); ?>
</body>

</html>
<?php /**PATH C:\Users\Adheey\Documents\Postpartum\laravel\resources\views\layouts\base.blade.php ENDPATH**/ ?>