<?php

$data = json_decode(
    file_get_contents('hasil/result.json'),
    true
);

?>
<!DOCTYPE html>
<html>

<head>
    <meta charset="utf-8">

    <title>Hasil Analisis</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet">

    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

</head>

<body>

    <div class="container mt-5">

        <div class="card shadow">

            <div class="card-header bg-success text-white">
                Hasil Analisis
            </div>

            <div class="card-body">

                <div class="row">

                    <div class="col-md-3">
                        <div class="alert alert-primary">
                            Accuracy<br>
                            <b><?= $data['accuracy'] ?>%</b>
                        </div>
                    </div>

                    <div class="col-md-3">
                        <div class="alert alert-success">
                            Precision<br>
                            <b><?= $data['precision'] ?>%</b>
                        </div>
                    </div>

                    <div class="col-md-3">
                        <div class="alert alert-warning">
                            Recall<br>
                            <b><?= $data['recall'] ?>%</b>
                        </div>
                    </div>

                    <div class="col-md-3">
                        <div class="alert alert-danger">
                            F1 Score<br>
                            <b><?= $data['f1'] ?>%</b>
                        </div>
                    </div>

                </div>

                <canvas id="grafik"></canvas>

            </div>

        </div>

        <div class="card mt-3">

            <div class="card-header">
                Grafik Loss Realtime
            </div>

            <div class="card-body">

                <canvas id="lossChart"></canvas>

            </div>

        </div>

        <div class="card mt-3">

            <div class="card-header bg-dark text-white">
                Log Training Backpropagation
            </div>

            <div class="card-body p-0">

                <pre id="logArea"
                    style="
                        height:500px;
                        overflow-y:auto;
                        background:#000;
                        color:#00ff00;
                        margin:0;
                        padding:15px;
                        font-size:13px;
                    ">
                    Memuat log...
                </pre>

            </div>

        </div>

    </div>

    <script>
        const ctx = document.getElementById('grafik');

        new Chart(ctx, {

            type: 'line',

            data: {
                labels: <?= json_encode($data['bulan']) ?>,
                datasets: [{
                    label: 'Pendapatan',
                    data: <?= json_encode($data['pendapatan']) ?>
                }]
            }

        });

        let chart;

        const ctx_loss =
            document
            .getElementById('lossChart')
            .getContext('2d');

        chart =
            new Chart(ctx_loss, {

                type: 'line',

                data: {
                    labels: [],
                    datasets: [
                        {
                            label: 'Loss',
                            data: [],
                            borderWidth: 1
                        },
                        {
                            label: 'Turun',
                            data: [],
                            borderWidth: 1
                        },
                        {
                            label: 'Stabil',
                            data: [],
                            borderWidth: 1
                        },
                        {
                            label: 'Naik',
                            data: [],
                            borderWidth: 1
                        }
                    ]
                },

                options: {
                    responsive: true,
                    animation: false
                }

            });

        setInterval(function() {

            fetch(
                    'hasil/loss.json?' + Date.now()
                )
                .then(r => r.json())
                .then(data => {

                    chart.data.labels =
                        data.map(
                            x => x.epoch
                        );

                    chart.data.datasets[0].data =
                        data.map(x => x.loss);

                    chart.data.datasets[1].data =
                        data.map(x => x.turun);

                    chart.data.datasets[2].data =
                        data.map(x => x.stabil);

                    chart.data.datasets[3].data =
                        data.map(x => x.naik);

                    chart.update();

                });

        }, 1000);

        // setInterval(function() {

        //     fetch(
        //             'hasil/training_log.txt?' + Date.now()
        //         )
        //         .then(r => r.text())
        //         .then(data => {

        //             let log =
        //                 document
        //                 .getElementById('logArea');

        //             log.textContent = data;

        //             log.scrollTop =
        //                 log.scrollHeight;

        //         });

        // }, 1000);

        function loadLog() {

            fetch(
                    'hasil/training_log.txt?' + Date.now()
                )
                .then(response => response.text())
                .then(data => {

                    const log =
                        document.getElementById('logArea');

                    log.textContent = data;

                    // auto scroll ke bawah
                    log.scrollTop =
                        log.scrollHeight;
                });

        }

        // setInterval(
        //     loadLog,
        //     1000
        // );

        loadLog();
    </script>


</body>

</html>