#version 3.7;

global_settings { assumed_gamma 1.0 }

#include "gly.pov"

// Recenter the exported geometry before placing four copies.
#declare Glycine = object {
    mol_0
    translate -(min_extent(mol_0_atoms) + max_extent(mol_0_atoms))/2
}

#declare HalfSide = 2.7;
object { Glycine translate <-HalfSide, -HalfSide, 0> }
object { Glycine translate < HalfSide, -HalfSide, 0> }
object { Glycine translate < HalfSide,  HalfSide, 0> }
object { Glycine translate <-HalfSide,  HalfSide, 0> }

background { color srgb <0.87, 0.91, 0.95> }

camera {
    orthographic
    location <0, 0, -20>
    right 11.5*x*image_width/image_height
    up 11.5*y
    look_at <0, 0, 0>
}

light_source { <-12, 16, -18> color rgb <0.85, 0.85, 0.85> }
light_source { <9, -6, -10> color rgb <0.30, 0.30, 0.30> }
