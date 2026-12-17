{
    "targets": [
        {
            "target_name": "node-libgpiod",
            "conditions": [
                ["OS=='linux'", {
                    "sources": [
                        "vendor/node-libgpiod/src/main.cc",
                        "vendor/node-libgpiod/src/misc.cc",
                        "vendor/node-libgpiod/src/bulk.cc",
                        "vendor/node-libgpiod/src/chip.cc",
                        "vendor/node-libgpiod/src/line.cc"
                    ],
                    "include_dirs": [
                        "<!(node -e \"require('nan')\")"
                    ],
                    "libraries": [
                        "-lgpiod"
                    ],
                    "cflags": [
                        "-O3",
                        "-DGPIOD_VERSION_MAJOR=1",
                        "-DGPIOD_VERSION_MINOR=5"
                    ],
                    "cflags_cc": [
                        "-Wno-deprecated-declarations"
                    ]
                }]
            ]
        }
    ]
}
