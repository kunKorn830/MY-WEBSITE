<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <title>โรงเรียนตัวอย่าง Korn School</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- Bootstrap -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    body { font-family: "Tahoma", sans-serif; }
    .navbar { background: #004aad; }
    .navbar a { color: white !important; }
    footer { background: #222; color: white; padding: 20px 0; margin-top: 30px; }
  </style>
</head>
<body>

  <!-- Navbar -->
  <nav class="navbar navbar-expand-lg">
    <div class="container">
      <a class="navbar-brand text-white" href="#">Korn School</a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#menu">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="menu">
        <ul class="navbar-nav ms-auto">
          <li class="nav-item"><a class="nav-link" href="#">หน้าแรก</a></li>
          <li class="nav-item"><a class="nav-link" href="#">เกี่ยวกับ</a></li>
          <li class="nav-item"><a class="nav-link" href="#">ข่าวสาร</a></li>
          <li class="nav-item"><a class="nav-link" href="#">ติดต่อ</a></li>
        </ul>
      </div>
    </div>
  </nav>

  <!-- Carousel -->
  <div id="slide" class="carousel slide" data-bs-ride="carousel">
    <div class="carousel-inner">
      <div class="carousel-item active">
        <img src="https://picsum.photos/1200/400?1" class="d-block w-100" alt="กิจกรรม1">
      </div>
      <div class="carousel-item">
        <img src="https://picsum.photos/1200/400?2" class="d-block w-100" alt="กิจกรรม2">
      </div>
      <div class="carousel-item">
        <img src="https://picsum.photos/1200/400?3" class="d-block w-100" alt="กิจกรรม3">
      </div>
    </div>
  </div>

  <!-- Content -->
  <div class="container my-5">
    <h2 class="text-center mb-4">ข่าวประชาสัมพันธ์</h2>
    <div class="row">
      <div class="col-md-4">
        <div class="card">
          <img src="https://picsum.photos/400/200?random=1" class="card-img-top" alt="">
          <div class="card-body">
            <h5 class="card-title">ประกาศที่ 1</h5>
            <p class="card-text">เนื้อหาสั้นๆ ของข่าว/กิจกรรม</p>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card">
          <img src="https://picsum.photos/400/200?random=2" class="card-img-top" alt="">
          <div class="card-body">
            <h5 class="card-title">ประกาศที่ 2</h5>
            <p class="card-text">เนื้อหาสั้นๆ ของข่าว/กิจกรรม</p>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card">
          <img src="https://picsum.photos/400/200?random=3" class="card-img-top" alt="">
          <div class="card-body">
            <h5 class="card-title">ประกาศที่ 3</h5>
            <p class="card-text">เนื้อหาสั้นๆ ของข่าว/กิจกรรม</p>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Footer -->
  <footer class="text-center">
    <p>© 2025 Korn School. All rights reserved.</p>
  </footer>

  <!-- Bootstrap JS -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
