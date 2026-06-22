<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Analisis Tren Penjualan</title>

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet">

</head>
<body>

<div class="container mt-5">

    <div class="card shadow">

        <div class="card-header bg-primary text-white">
            Analisis Tren Penjualan E-Commerce
        </div>

        <div class="card-body">

            <form id="uploadForm" enctype="multipart/form-data">

                <div class="mb-3">
                    <label>File Excel</label>

                    <input
                        type="file"
                        name="file"
                        class="form-control"
                        accept=".xlsx,.xls,.csv"
                        required>
                </div>

                <button class="btn btn-success">
                    Upload & Analisis
                </button>

            </form>

            <hr>

            <div id="loadingArea" style="display:none">

                <h5 id="statusText">
                    Memulai proses...
                </h5>

                <div class="progress">

                    <div
                        id="progressBar"
                        class="progress-bar progress-bar-striped progress-bar-animated"
                        style="width:0%">
                        0%
                    </div>

                </div>

            </div>

        </div>

    </div>

</div>

<script>

document.getElementById('uploadForm').addEventListener('submit',function(e){

    e.preventDefault();

    let formData = new FormData(this);

    document.getElementById('loadingArea').style.display='block';

    fetch('proses.php',{
        method:'POST',
        body:formData
    });

    let timer = setInterval(function(){

        fetch('hasil/progress.json?'+Date.now())
        .then(r=>r.json())
        .then(data=>{

            document.getElementById('progressBar').style.width =
                data.progress+'%';

            document.getElementById('progressBar').innerHTML =
                data.progress+'%';

            document.getElementById('statusText').innerHTML =
                data.status;

            if(data.progress>=100){

                clearInterval(timer);

                setTimeout(function(){

                    location.href='hasil.php';

                },1000);

            }

        })
        .catch(()=>{});

    },1000);

});

</script>

</body>
</html>