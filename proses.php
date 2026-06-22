<?php

if(!is_dir('uploads')){
    mkdir('uploads');
}

if(!is_dir('hasil')){
    mkdir('hasil');
}

move_uploaded_file(
    $_FILES['file']['tmp_name'],
    'uploads/data.xlsx'
);

file_put_contents(
    'hasil/progress.json',
    json_encode([
        'progress'=>1,
        'status'=>'Upload selesai'
    ])
);

$cmd =
'python python/perhitungan.py';

if(strtoupper(substr(PHP_OS,0,3))==='WIN'){
    pclose(
        popen("start /B ".$cmd,"r")
    );
}else{
    exec($cmd." > /dev/null 2>&1 &");
}

echo "OK";