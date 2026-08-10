<script setup>
    import kedarkantha from '../../assets/images/Kedarkantha-Trek.png'
    import Tungnath from '../../assets/images/tungnath-trek.png'
    import  HamptaPass from '../../assets/images/Hampta-Pass.png'

</script>


<template>
  <div class="home">

    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg navbar-dark px-5">

      <div class="container-fluid">

          <RouterLink class="navbar-brand fw-bold fs-2" to="/">
              🏔️ TrekMate
          </RouterLink>
        <div class="ms-auto">

          <RouterLink class="btn btn-outline-light me-2" to="/login">
            Login
          </RouterLink>

          <RouterLink class="btn btn-success" to="/register">
            Register
          </RouterLink>

        </div>

      </div>

    </nav>



    <!-- Hero Section -->

    <section class="hero">

      <div class="overlay">

        <div class="container">

          <div class="row align-items-center vh-100">

            <div class="col-md-7 text-white">

              <h1 class="display-3 fw-bold">
                Explore Nature
              </h1>

              <h2 class="mb-4">
                Your Adventure Starts Here
              </h2>

              <p class="lead">

                Discover India's most beautiful trekking destinations.
                Book treks, explore mountains and start your next
                unforgettable adventure with TrekMate.

              </p>

              <RouterLink
                to="/register"
                class="btn btn-success btn-lg me-3"
              >
                Get Started
              </RouterLink>

              <RouterLink
                to="/login"
                class="btn btn-outline-light btn-lg"
              >
                Login
              </RouterLink>

            </div>

          </div>

        </div>

      </div>

    </section>




    <!-- Features -->

    <section class="features py-5">

      <div class="container">

        <h2 class="text-center mb-5">
          Why Choose TrekMate?
        </h2>

        <div class="row">

          <div class="col-md-4">

            <div class="card shadow text-center p-4">

              <h3>🥾</h3>

              <h4>Easy Booking</h4>

              <p>
                Book your favourite trek in just a few clicks.
              </p>

            </div>

          </div>

          <div class="col-md-4">

            <div class="card shadow text-center p-4">

              <h3>🗺️</h3>

              <h4>Best Locations</h4>

              <p>
                Explore famous trekking destinations across India.
              </p>

            </div>

          </div>

          <div class="col-md-4">

            <div class="card shadow text-center p-4">

              <h3>⭐</h3>

              <h4>Expert Guides</h4>

              <p>
                Every trek is managed by experienced staff members.
              </p>

            </div>

          </div>

        </div>

      </div>

    </section>




    <!-- Popular Treks -->

    <section class="py-5 bg-light">

      <div class="container">

        <h2 class="text-center mb-5">
          Popular Treks
        </h2>

        <div class="row">

          <div class="col-md-4">

            <div class="card shadow">

              <img
                :src="kedarkantha"
                class="card-img-top"
              >

              <div class="card-body">

                <h4>Kedarkantha Trek</h4>

                <p>Starting From ₹5,999</p>

              </div>

            </div>

          </div>

          <div class="col-md-4">

            <div class="card shadow">

              <img
                :src="HamptaPass"
                class="card-img-top"
              >

              <div class="card-body">

                <h4>Hampta Pass</h4>

                <p>Starting From ₹7,499</p>

              </div>

            </div>

          </div>

          <div class="col-md-4">

            <div class="card shadow">

              <img
                :src="Tungnath"
                class="card-img-top"
              >

              <div class="card-body">

                <h4>Tungnath Trek</h4>

                <p>Starting From ₹6,499</p>

              </div>

            </div>

          </div>

        </div>

      </div>

    </section>




    <!-- Footer -->

    <footer class="footer">

      <p>
        © 2026 TrekMate | Your Adventure Starts Here
      </p>

    </footer>

  </div>
</template>



<style scoped>

body{
    margin:0;
    font-family:Arial, Helvetica, sans-serif;
}

.home{
    width:100%;
}

.hero{
    background:url("../../assets/images/home-bg.png");
    background-size:cover;
    background-position:center;
    height:100vh;
}

.overlay{
    width:100%;
    height:100%;
    background:rgba(0,0,0,0.45);
}

.navbar{
    position:absolute;
    width:100%;
    z-index:100;
    padding:20px 60px;
}

.navbar-brand{
    font-size:32px;
    font-weight:bold;
}

.hero h1{
    font-size:60px;
    font-weight:bold;
}

.hero h2{
    font-size:35px;
    margin-bottom:20px;
}

.hero p{
    font-size:20px;
    max-width:600px;
    margin-bottom:30px;
}

.btn-success{
    background:#198754;
    border:none;
    padding:12px 30px;
}

.btn-outline-light{
    padding:12px 30px;
}

.features{
    padding:80px 0;
    background:#f8f9fa;
}

.features h2{
    text-align:center;
    margin-bottom:50px;
}

.card{
    border:none;
    border-radius:15px;
    transition:0.3s;
}



.card img{
    height:220px;
    object-fit:cover;
}

.footer{
    background:#14532d;
    color:white;
    text-align:center;
    padding:20px;
}

</style>