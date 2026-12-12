PROTOCOLS = {
    340: {
        "names": ["1.12.2"],
        "protocol": 340,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3},
                "out": {"login_start": 0},
            },
            "play": {
                "in": {"login": 35, "kick_disconnect": 26, "keep_alive": 31, "position": 47, "resource_pack_send": 52},
                "out": {"keep_alive": 11, "teleport_confirm": 0, "settings": 4, "resource_pack_receive": 24},
            },
        },
    },
    393: {
        "names": ["1.13"],
        "protocol": 393,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 27, "keep_alive": 33, "position": 50, "resource_pack_send": 55},
                "out": {"keep_alive": 14, "teleport_confirm": 0, "settings": 4, "resource_pack_receive": 29},
            },
        },
    },
    401: {
        "names": ["1.13.1"],
        "protocol": 401,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 27, "keep_alive": 33, "position": 50, "resource_pack_send": 55},
                "out": {"keep_alive": 14, "teleport_confirm": 0, "settings": 4, "resource_pack_receive": 29},
            },
        },
    },
    404: {
        "names": ["1.13.2"],
        "protocol": 404,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 27, "keep_alive": 33, "position": 50, "resource_pack_send": 55},
                "out": {"keep_alive": 14, "teleport_confirm": 0, "settings": 4, "resource_pack_receive": 29},
            },
        },
    },
    477: {
        "names": ["1.14"],
        "protocol": 477,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 26, "keep_alive": 32, "position": 53, "resource_pack_send": 57},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    480: {
        "names": ["1.14.1"],
        "protocol": 480,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 26, "keep_alive": 32, "position": 53, "resource_pack_send": 57},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    490: {
        "names": ["1.14.3"],
        "protocol": 490,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 26, "keep_alive": 32, "position": 53, "resource_pack_send": 57},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    498: {
        "names": ["1.14.4"],
        "protocol": 498,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 26, "keep_alive": 32, "position": 53, "resource_pack_send": 57},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    573: {
        "names": ["1.15"],
        "protocol": 573,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 27, "keep_alive": 33, "position": 54, "resource_pack_send": 58},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    575: {
        "names": ["1.15.1"],
        "protocol": 575,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 27, "keep_alive": 33, "position": 54, "resource_pack_send": 58},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    578: {
        "names": ["1.15.2"],
        "protocol": 578,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 27, "keep_alive": 33, "position": 54, "resource_pack_send": 58},
                "out": {"keep_alive": 15, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 31},
            },
        },
    },
    735: {
        "names": ["1.16"],
        "protocol": 735,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 26, "keep_alive": 32, "position": 53, "resource_pack_send": 57},
                "out": {"keep_alive": 16, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 32},
            },
        },
    },
    736: {
        "names": ["1.16.1"],
        "protocol": 736,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 26, "keep_alive": 32, "position": 53, "resource_pack_send": 57},
                "out": {"keep_alive": 16, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 32},
            },
        },
    },
    751: {
        "names": ["1.16.2"],
        "protocol": 751,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 36, "kick_disconnect": 25, "keep_alive": 31, "position": 52, "resource_pack_send": 56},
                "out": {"keep_alive": 16, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    753: {
        "names": ["1.16.3"],
        "protocol": 753,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 36, "kick_disconnect": 25, "keep_alive": 31, "position": 52, "resource_pack_send": 56},
                "out": {"keep_alive": 16, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    754: {
        "names": ["1.16.4", "1.16.5"],
        "protocol": 754,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 36, "kick_disconnect": 25, "keep_alive": 31, "position": 52, "resource_pack_send": 56},
                "out": {"keep_alive": 16, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    755: {
        "names": ["1.17"],
        "protocol": 755,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["disableTextFiltering", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 26, "keep_alive": 33, "ping": 48, "position": 56, "resource_pack_send": 60},
                "out": {"keep_alive": 15, "pong": 29, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    756: {
        "names": ["1.17.1"],
        "protocol": 756,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["disableTextFiltering", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 26, "keep_alive": 33, "ping": 48, "position": 56, "resource_pack_send": 60},
                "out": {"keep_alive": 15, "pong": 29, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    757: {
        "names": ["1.18", "1.18.1"],
        "protocol": 757,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 26, "keep_alive": 33, "ping": 48, "position": 56, "resource_pack_send": 60},
                "out": {"keep_alive": 15, "pong": 29, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    758: {
        "names": ["1.18.2"],
        "protocol": 758,
        "configuration": False,
        "login_start": ["username"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 38, "kick_disconnect": 26, "keep_alive": 33, "ping": 48, "position": 56, "resource_pack_send": 60},
                "out": {"keep_alive": 15, "pong": 29, "teleport_confirm": 0, "settings": 5, "resource_pack_receive": 33},
            },
        },
    },
    759: {
        "names": ["1.19"],
        "protocol": 759,
        "configuration": False,
        "login_start": ["username", "absent"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 35, "kick_disconnect": 23, "keep_alive": 30, "ping": 45, "position": 54, "resource_pack_send": 58},
                "out": {"keep_alive": 17, "pong": 31, "teleport_confirm": 0, "settings": 7, "resource_pack_receive": 35},
            },
        },
    },
    760: {
        "names": ["1.19.2"],
        "protocol": 760,
        "configuration": False,
        "login_start": ["username", "absent", "absent"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 37, "kick_disconnect": 25, "keep_alive": 32, "ping": 47, "position": 57, "resource_pack_send": 61},
                "out": {"keep_alive": 18, "pong": 32, "teleport_confirm": 0, "settings": 8, "resource_pack_receive": 36},
            },
        },
    },
    761: {
        "names": ["1.19.3"],
        "protocol": 761,
        "configuration": False,
        "login_start": ["username", "absent"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 36, "kick_disconnect": 23, "keep_alive": 31, "ping": 46, "position": 56, "resource_pack_send": 60},
                "out": {"keep_alive": 17, "pong": 31, "teleport_confirm": 0, "settings": 7, "resource_pack_receive": 36},
            },
        },
    },
    762: {
        "names": ["1.19.4"],
        "protocol": 762,
        "configuration": False,
        "login_start": ["username", "absent"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 40, "kick_disconnect": 26, "keep_alive": 35, "ping": 50, "position": 60, "resource_pack_send": 64},
                "out": {"keep_alive": 18, "pong": 32, "teleport_confirm": 0, "settings": 8, "resource_pack_receive": 36},
            },
        },
    },
    763: {
        "names": ["1.20", "1.20.1"],
        "protocol": 763,
        "configuration": False,
        "login_start": ["username", "absent"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2},
            },
            "play": {
                "in": {"login": 40, "kick_disconnect": 26, "keep_alive": 35, "ping": 50, "position": 60, "resource_pack_send": 64},
                "out": {"keep_alive": 18, "pong": 32, "teleport_confirm": 0, "settings": 8, "resource_pack_receive": 36},
            },
        },
    },
    764: {
        "names": ["1.20.2"],
        "protocol": 764,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": False,
        "pack_uuid": False,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3},
            },
            "configuration": {
                "in": {"disconnect": 1, "finish_configuration": 2, "keep_alive": 3, "ping": 4},
                "out": {"finish_configuration": 2, "keep_alive": 3, "pong": 4, "settings": 0, "resource_pack_receive": 5},
            },
            "play": {
                "in": {"login": 41, "kick_disconnect": 27, "keep_alive": 36, "ping": 51, "position": 62, "start_configuration": 101, "resource_pack_send": 66},
                "out": {"keep_alive": 20, "pong": 35, "teleport_confirm": 0, "configuration_acknowledged": 11, "settings": 9, "resource_pack_receive": 39},
            },
        },
    },
    765: {
        "names": ["1.20.3", "1.20.4"],
        "protocol": 765,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3},
            },
            "configuration": {
                "in": {"disconnect": 1, "finish_configuration": 2, "keep_alive": 3, "ping": 4, "add_resource_pack": 7},
                "out": {"finish_configuration": 2, "keep_alive": 3, "pong": 4, "settings": 0, "resource_pack_receive": 5},
            },
            "play": {
                "in": {"login": 41, "kick_disconnect": 27, "keep_alive": 36, "ping": 51, "position": 62, "start_configuration": 103, "add_resource_pack": 68},
                "out": {"keep_alive": 21, "pong": 36, "teleport_confirm": 0, "configuration_acknowledged": 11, "settings": 9, "resource_pack_receive": 40},
            },
        },
    },
    766: {
        "names": ["1.20.5", "1.20.6"],
        "protocol": 766,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 43, "kick_disconnect": 29, "keep_alive": 38, "ping": 53, "position": 64, "start_configuration": 105, "add_resource_pack": 70, "cookie_request": 22},
                "out": {"keep_alive": 24, "pong": 39, "teleport_confirm": 0, "configuration_acknowledged": 12, "settings": 10, "resource_pack_receive": 43, "cookie_response": 17},
            },
        },
    },
    767: {
        "names": ["1.21", "1.21.1"],
        "protocol": 767,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"]],
        "teleport_offset": 33,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 43, "kick_disconnect": 29, "keep_alive": 38, "ping": 53, "position": 64, "start_configuration": 105, "add_resource_pack": 70, "cookie_request": 22},
                "out": {"keep_alive": 24, "pong": 39, "teleport_confirm": 0, "configuration_acknowledged": 12, "settings": 10, "resource_pack_receive": 43, "cookie_response": 17},
            },
        },
    },
    768: {
        "names": ["1.21.3"],
        "protocol": 768,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 44, "kick_disconnect": 29, "keep_alive": 39, "ping": 55, "position": 66, "start_configuration": 112, "add_resource_pack": 75, "cookie_request": 22},
                "out": {"keep_alive": 26, "pong": 41, "teleport_confirm": 0, "configuration_acknowledged": 14, "settings": 12, "resource_pack_receive": 45, "cookie_response": 19},
            },
        },
    },
    769: {
        "names": ["1.21.4"],
        "protocol": 769,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 44, "kick_disconnect": 29, "keep_alive": 39, "ping": 55, "position": 66, "start_configuration": 112, "add_resource_pack": 75, "cookie_request": 22},
                "out": {"keep_alive": 26, "pong": 43, "teleport_confirm": 0, "configuration_acknowledged": 14, "settings": 12, "resource_pack_receive": 47, "player_loaded": 42, "cookie_response": 19},
            },
        },
    },
    770: {
        "names": ["1.21.5"],
        "protocol": 770,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 43, "kick_disconnect": 28, "keep_alive": 38, "ping": 54, "position": 65, "start_configuration": 111, "add_resource_pack": 74, "cookie_request": 21},
                "out": {"keep_alive": 26, "pong": 43, "teleport_confirm": 0, "configuration_acknowledged": 14, "settings": 12, "resource_pack_receive": 47, "player_loaded": 42, "cookie_response": 19},
            },
        },
    },
    771: {
        "names": ["1.21.6"],
        "protocol": 771,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 43, "kick_disconnect": 28, "keep_alive": 38, "ping": 54, "position": 65, "start_configuration": 111, "add_resource_pack": 74, "cookie_request": 21},
                "out": {"keep_alive": 27, "pong": 44, "teleport_confirm": 0, "configuration_acknowledged": 15, "settings": 13, "resource_pack_receive": 48, "player_loaded": 43, "cookie_response": 20},
            },
        },
    },
    772: {
        "names": ["1.21.8"],
        "protocol": 772,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1},
            },
            "play": {
                "in": {"login": 43, "kick_disconnect": 28, "keep_alive": 38, "ping": 54, "position": 65, "start_configuration": 111, "add_resource_pack": 74, "cookie_request": 21},
                "out": {"keep_alive": 27, "pong": 44, "teleport_confirm": 0, "configuration_acknowledged": 15, "settings": 13, "resource_pack_receive": 48, "player_loaded": 43, "cookie_response": 20},
            },
        },
    },
    773: {
        "names": ["1.21.9", "1.21.10"],
        "protocol": 773,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0, "code_of_conduct": 19},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1, "accept_code_of_conduct": 9},
            },
            "play": {
                "in": {"login": 48, "kick_disconnect": 32, "keep_alive": 43, "ping": 59, "position": 70, "start_configuration": 116, "add_resource_pack": 79, "cookie_request": 21},
                "out": {"keep_alive": 27, "pong": 44, "teleport_confirm": 0, "configuration_acknowledged": 15, "settings": 13, "resource_pack_receive": 48, "player_loaded": 43, "cookie_response": 20},
            },
        },
    },
    774: {
        "names": ["1.21.11"],
        "protocol": 774,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0, "code_of_conduct": 19},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1, "accept_code_of_conduct": 9},
            },
            "play": {
                "in": {"login": 48, "kick_disconnect": 32, "keep_alive": 43, "ping": 59, "position": 70, "start_configuration": 116, "add_resource_pack": 79, "cookie_request": 21},
                "out": {"keep_alive": 27, "pong": 44, "teleport_confirm": 0, "configuration_acknowledged": 15, "settings": 13, "resource_pack_receive": 48, "player_loaded": 43, "cookie_response": 20},
            },
        },
    },
    775: {
        "names": ["26.1"],
        "protocol": 775,
        "configuration": True,
        "login_start": ["username", "uuid"],
        "settings": [["locale", "string"], ["viewDistance", "i8"], ["chatFlags", "varint"], ["chatColors", "bool"], ["skinParts", "u8"], ["mainHand", "varint"], ["enableTextFiltering", "bool"], ["enableServerListing", "bool"], ["particleStatus", "varint"]],
        "teleport_offset": 0,
        "nbt_reason": True,
        "pack_uuid": True,
        "packets": {
            "login": {
                "in": {"disconnect": 0, "encryption_begin": 1, "success": 2, "compress": 3, "login_plugin_request": 4, "cookie_request": 5},
                "out": {"login_start": 0, "login_plugin_response": 2, "login_acknowledged": 3, "cookie_response": 4},
            },
            "configuration": {
                "in": {"disconnect": 2, "finish_configuration": 3, "keep_alive": 4, "ping": 5, "select_known_packs": 14, "add_resource_pack": 9, "cookie_request": 0, "code_of_conduct": 19},
                "out": {"finish_configuration": 3, "keep_alive": 4, "pong": 5, "select_known_packs": 7, "settings": 0, "resource_pack_receive": 6, "cookie_response": 1, "accept_code_of_conduct": 9},
            },
            "play": {
                "in": {"login": 49, "kick_disconnect": 32, "keep_alive": 44, "ping": 61, "position": 72, "start_configuration": 118, "add_resource_pack": 81, "cookie_request": 21},
                "out": {"keep_alive": 28, "pong": 45, "teleport_confirm": 0, "configuration_acknowledged": 16, "settings": 14, "resource_pack_receive": 49, "player_loaded": 44, "cookie_response": 21},
            },
        },
    },
}
