// Roland TD-1 — foldable wall bracket for horizontal rack pipes (no floor post).
// Bed target: 300 x 300 mm (30 x 30 cm).
//
// Export parts:
//   openscad -D 'part="one_piece"' -o stl/horizontal_wall_bracket_arm.stl ...
//   openscad -D 'part="hinge_plate"' -o stl/hinge_plate.stl ...
//   openscad -D 'part="arm_upper"' -o stl/arm_clamp_upper.stl ...
//   openscad -D 'part="clamp_lower"' -o stl/pipe_clamp_lower_half.stl ...

BED_MM = 300;
BED_MARGIN = 8;

PIPE_OD = 25.4;
PIPE_CLEARANCE = 0.35;
PIPE_ID_EFFECTIVE = PIPE_OD + PIPE_CLEARANCE;

M5_CLEAR = 5.2;
M6_CLEAR = 6.4;

HINGE_PLATE_W = 100;
HINGE_PLATE_H = 72;
HINGE_PLATE_T = 6;

// Longer arm fits 300 mm bed in one piece (100 + 130 + clamp ~ 20 < 300)
ARM_LENGTH = 130;
ARM_WIDTH = 30;
ARM_HEIGHT = 24;

CLAMP_SHELL = 7;
CLAMP_BOLT_SPREAD = 34;
CLAMP_BOLT_EAR = 12;
CLAMP_EXT = CLAMP_SHELL + PIPE_ID_EFFECTIVE / 2 + 4;

CONNECTOR_OVERLAP = 14;
CONNECTOR_BOLT_SPREAD = 22;

module pipe_bore_cutter(length = 40) {
    translate([0, 0, -length / 2])
        rotate([0, 90, 0])
            cylinder(h = length, d = PIPE_ID_EFFECTIVE, $fn = 64);
}

module clamp_bolt_holes(z = 0) {
    for (y = [-CLAMP_BOLT_SPREAD / 2, CLAMP_BOLT_SPREAD / 2]) {
        translate([0, y, z])
            cylinder(h = 30, d = M5_CLEAR, center = true, $fn = 24);
    }
}

module arm_connector_block() {
    difference() {
        cube([CONNECTOR_OVERLAP, ARM_WIDTH, ARM_HEIGHT]);
        for (y = [-CONNECTOR_BOLT_SPREAD / 2, CONNECTOR_BOLT_SPREAD / 2]) {
            translate([CONNECTOR_OVERLAP / 2, ARM_WIDTH / 2 + y, ARM_HEIGHT / 2])
                cylinder(h = ARM_HEIGHT + 2, d = M5_CLEAR, center = true, $fn = 24);
        }
    }
}

module pipe_clamp_upper_half(arm_extension = 0) {
    difference() {
        union() {
            if (arm_extension > 0) {
                translate([-arm_extension, -ARM_WIDTH / 2, 0])
                    cube([arm_extension, ARM_WIDTH, ARM_HEIGHT]);
            }
            translate([0, -(PIPE_ID_EFFECTIVE / 2 + CLAMP_SHELL), 0])
                cube([CLAMP_EXT, PIPE_ID_EFFECTIVE + 2 * CLAMP_SHELL, ARM_HEIGHT]);
            for (y = [-CLAMP_BOLT_SPREAD / 2, CLAMP_BOLT_SPREAD / 2]) {
                translate([CLAMP_BOLT_EAR, y, ARM_HEIGHT / 2])
                    rotate([90, 0, 0])
                        cylinder(h = CLAMP_BOLT_EAR + 2, d = CLAMP_BOLT_EAR * 2, center = true, $fn = 32);
            }
        }
        intersection() {
            pipe_bore_cutter(60);
            translate([-30, 0, -ARM_HEIGHT / 2])
                cube([60, 80, ARM_HEIGHT], center = true);
        }
        clamp_bolt_holes(ARM_HEIGHT / 2);
    }
}

module pipe_clamp_lower_half() {
    difference() {
        union() {
            translate([0, -(PIPE_ID_EFFECTIVE / 2 + CLAMP_SHELL), 0])
                cube([CLAMP_EXT, PIPE_ID_EFFECTIVE + 2 * CLAMP_SHELL, ARM_HEIGHT]);
            for (y = [-CLAMP_BOLT_SPREAD / 2, CLAMP_BOLT_SPREAD / 2]) {
                translate([CLAMP_BOLT_EAR, y, ARM_HEIGHT / 2])
                    rotate([90, 0, 0])
                        cylinder(h = CLAMP_BOLT_EAR + 2, d = CLAMP_BOLT_EAR * 2, center = true, $fn = 32);
            }
        }
        intersection() {
            pipe_bore_cutter(60);
            translate([-30, 0, ARM_HEIGHT / 2])
                cube([60, 80, ARM_HEIGHT], center = true);
        }
        clamp_bolt_holes(ARM_HEIGHT / 2);
        for (y = [-CLAMP_BOLT_SPREAD / 2, CLAMP_BOLT_SPREAD / 2]) {
            translate([CLAMP_BOLT_EAR - 4, y, 2])
                cylinder(h = 4.2, d = 8.2, $fn = 6);
        }
    }
}

module hinge_mount_plate(with_arm_holes = false) {
    difference() {
        cube([HINGE_PLATE_W, HINGE_PLATE_H, HINGE_PLATE_T]);
        for (x = [22, HINGE_PLATE_W - 22]) {
            for (y = [18, HINGE_PLATE_H - 18]) {
                translate([x, y, -1])
                    cylinder(h = HINGE_PLATE_T + 2, d = M6_CLEAR, $fn = 24);
            }
        }
        for (x = [HINGE_PLATE_W / 2 - 20, HINGE_PLATE_W / 2 + 20]) {
            translate([x, HINGE_PLATE_H / 2, -1])
                cylinder(h = HINGE_PLATE_T + 2, d = M5_CLEAR, $fn = 24);
        }
        if (with_arm_holes) {
            y_center = HINGE_PLATE_H / 2;
            for (y = [y_center - CONNECTOR_BOLT_SPREAD / 2, y_center + CONNECTOR_BOLT_SPREAD / 2]) {
                translate([HINGE_PLATE_W - CONNECTOR_OVERLAP / 2, y, -1])
                    cylinder(h = HINGE_PLATE_T + ARM_HEIGHT + 2, d = M5_CLEAR, $fn = 24);
            }
        }
    }
}

module arm_clamp_upper_only() {
    union() {
        arm_connector_block();
        translate([CONNECTOR_OVERLAP, 0, 0])
            pipe_clamp_upper_half(ARM_LENGTH);
        translate([CONNECTOR_OVERLAP + ARM_LENGTH - 8, ARM_WIDTH / 2 + 6, ARM_HEIGHT / 2])
            rotate([90, 0, 0])
                cylinder(h = 10, d = M5_CLEAR, center = true, $fn = 24);
    }
}

module horizontal_wall_bracket_arm() {
    y_offset = (HINGE_PLATE_H - ARM_WIDTH) / 2;
    union() {
        translate([0, y_offset, HINGE_PLATE_T])
            hinge_mount_plate(with_arm_holes = false);
        translate([HINGE_PLATE_W - CONNECTOR_OVERLAP, y_offset, HINGE_PLATE_T])
            arm_clamp_upper_only();
    }
}

module hinge_plate_only() {
    hinge_mount_plate(with_arm_holes = true);
}

// --- Export ---
part = "preview";

if (part == "one_piece") {
    horizontal_wall_bracket_arm();
} else if (part == "hinge_plate") {
    hinge_plate_only();
} else if (part == "arm_upper") {
    arm_clamp_upper_only();
} else if (part == "clamp_lower") {
    pipe_clamp_lower_half();
} else {
    horizontal_wall_bracket_arm();
    translate([0, PIPE_ID_EFFECTIVE + 2 * CLAMP_SHELL + 14, HINGE_PLATE_T])
        pipe_clamp_lower_half();
}
