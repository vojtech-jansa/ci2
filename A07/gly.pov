#include "babel_povray3.inc"



//Coodinates of atoms 1 - 10
#declare mol_0_pos_1 = <1.11502,-0.121224,0.0911506>;
#declare mol_0_pos_2 = <2.59144,0.0184636,-0.0112719>;
#declare mol_0_pos_3 = <3.08471,0.937733,1.10343>;
#declare mol_0_pos_4 = <4.1496,1.53232,1.10207>;
#declare mol_0_pos_5 = <2.19086,0.992876,2.12556>;
#declare mol_0_pos_6 = <0.820023,-0.783786,-0.630952>;
#declare mol_0_pos_7 = <0.698788,0.768006,-0.208936>;
#declare mol_0_pos_8 = <2.85784,0.440191,-0.983236>;
#declare mol_0_pos_9 = <3.05983,-0.961148,0.120518>;
#declare mol_0_pos_10 = <1.42745,0.426158,1.85068>;

//Povray-description of atoms 1 - 10
#declare mol_0_atom1 = object {
	  Atom_N
	  translate mol_0_pos_1
	 }
#declare mol_0_atom2 = object {
	  Atom_C
	  translate mol_0_pos_2
	 }
#declare mol_0_atom3 = object {
	  Atom_C
	  translate mol_0_pos_3
	 }
#declare mol_0_atom4 = object {
	  Atom_O
	  translate mol_0_pos_4
	 }
#declare mol_0_atom5 = object {
	  Atom_O
	  translate mol_0_pos_5
	 }
#declare mol_0_atom6 = object {
	  Atom_H
	  translate mol_0_pos_6
	 }
#declare mol_0_atom7 = object {
	  Atom_H
	  translate mol_0_pos_7
	 }
#declare mol_0_atom8 = object {
	  Atom_H
	  translate mol_0_pos_8
	 }
#declare mol_0_atom9 = object {
	  Atom_H
	  translate mol_0_pos_9
	 }
#declare mol_0_atom10 = object {
	  Atom_H
	  translate mol_0_pos_10
	 }

//Povray-description of bonds 1 - 9
#if (BAS)
#declare mol_0_bond0 = object {
	  bond_1
	  scale <1.48655,1.0000,1.0000>
	  rotate <0.0000,0.0000,5.39191>
	  rotate <0.0000,3.96838,0.0000>
	  translate mol_0_pos_1
	 }
#declare mol_0_bond1 = object {
	  bond_1
	  scale <1.52674,1.0000,1.0000>
	  rotate <0.0000,0.0000,37.0213>
	  rotate <0.0000,-66.1299,0.0000>
	  translate mol_0_pos_2
	 }
#declare mol_0_bond2 = object {
	  bond_2
	  scale <1.21964,1.0000,1.0000>
	  rotate <0.0000,0.0000,29.1768>
	  rotate <0.0000,0.0730779,0.0000>
	  translate mol_0_pos_3
	 }
#declare mol_0_bond3 = object {
	  bond_1
	  scale <1.35895,1.0000,1.0000>
	  rotate <0.0000,0.0000,2.32554>
	  rotate <0.0000,-131.17,0.0000>
	  translate mol_0_pos_3
	 }
#declare mol_0_bond4 = object {
	  bond_1
	  scale <1.02345,1.0000,1.0000>
	  rotate <0.0000,0.0000,-40.3446>
	  rotate <0.0000,112.221,0.0000>
	  translate mol_0_pos_1
	 }
#declare mol_0_bond5 = object {
	  bond_1
	  scale <1.02666,1.0000,1.0000>
	  rotate <0.0000,0.0000,60.013>
	  rotate <0.0000,144.21,0.0000>
	  translate mol_0_pos_1
	 }
#declare mol_0_bond6 = object {
	  bond_1
	  scale <1.09249,1.0000,1.0000>
	  rotate <0.0000,0.0000,22.7073>
	  rotate <0.0000,74.6723,0.0000>
	  translate mol_0_pos_2
	 }
#declare mol_0_bond7 = object {
	  bond_1
	  scale <1.0938,1.0000,1.0000>
	  rotate <0.0000,0.0000,-63.5861>
	  rotate <0.0000,-15.7148,0.0000>
	  translate mol_0_pos_2
	 }
#declare mol_0_bond8 = object {
	  bond_1
	  scale <0.989705,1.0000,1.0000>
	  rotate <0.0000,0.0000,-34.9326>
	  rotate <0.0000,160.198,0.0000>
	  translate mol_0_pos_5
	 }
#end //(BAS-Bonds)

#if (CST)
#declare mol_0_bond0 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_N3}
	    scale <0.743273,1.0000,1.0000>
	    rotate <0.0000,0.0000,5.39191>
	    rotate <0.0000,3.96838,0.0000>
	    translate mol_0_pos_1
	   }
	   object {
	    bond_1
	    pigment{color Color_C3}
	    scale <0.743273,1.0000,1.0000>
	    rotate <0.0000,0.0000,185.392>
	    rotate <0.0000,3.96838,0.0000>
	    translate mol_0_pos_2
	   }
	  }
	 }

#declare mol_0_bond1 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_C3}
	    scale <0.763371,1.0000,1.0000>
	    rotate <0.0000,0.0000,37.0213>
	    rotate <0.0000,-66.1299,0.0000>
	    translate mol_0_pos_2
	   }
	   object {
	    bond_1
	    pigment{color Color_C2}
	    scale <0.763371,1.0000,1.0000>
	    rotate <0.0000,0.0000,217.021>
	    rotate <0.0000,-66.1299,0.0000>
	    translate mol_0_pos_3
	   }
	  }
	 }

#declare mol_0_bond2 = object {
	  union {
	   object {
	    bond_2
	    pigment{color Color_C2}
	    scale <0.609822,1.0000,1.0000>
	    rotate <0.0000,0.0000,29.1768>
	    rotate <0.0000,0.0730779,0.0000>
	    translate mol_0_pos_3
	   }
	   object {
	    bond_2
	    pigment{color Color_O2}
	    scale <0.609822,1.0000,1.0000>
	    rotate <0.0000,0.0000,209.177>
	    rotate <0.0000,0.0730779,0.0000>
	    translate mol_0_pos_4
	   }
	  }
	 }

#declare mol_0_bond3 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_C2}
	    scale <0.679474,1.0000,1.0000>
	    rotate <0.0000,0.0000,2.32554>
	    rotate <0.0000,-131.17,0.0000>
	    translate mol_0_pos_3
	   }
	   object {
	    bond_1
	    pigment{color Color_O3}
	    scale <0.679474,1.0000,1.0000>
	    rotate <0.0000,0.0000,182.326>
	    rotate <0.0000,-131.17,0.0000>
	    translate mol_0_pos_5
	   }
	  }
	 }

#declare mol_0_bond4 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_N3}
	    scale <0.511723,1.0000,1.0000>
	    rotate <0.0000,0.0000,-40.3446>
	    rotate <0.0000,112.221,0.0000>
	    translate mol_0_pos_1
	   }
	   object {
	    bond_1
	    pigment{color Color_H}
	    scale <0.511723,1.0000,1.0000>
	    rotate <0.0000,0.0000,139.655>
	    rotate <0.0000,112.221,0.0000>
	    translate mol_0_pos_6
	   }
	  }
	 }

#declare mol_0_bond5 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_N3}
	    scale <0.513329,1.0000,1.0000>
	    rotate <0.0000,0.0000,60.013>
	    rotate <0.0000,144.21,0.0000>
	    translate mol_0_pos_1
	   }
	   object {
	    bond_1
	    pigment{color Color_H}
	    scale <0.513329,1.0000,1.0000>
	    rotate <0.0000,0.0000,240.013>
	    rotate <0.0000,144.21,0.0000>
	    translate mol_0_pos_7
	   }
	  }
	 }

#declare mol_0_bond6 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_C3}
	    scale <0.546246,1.0000,1.0000>
	    rotate <0.0000,0.0000,22.7073>
	    rotate <0.0000,74.6723,0.0000>
	    translate mol_0_pos_2
	   }
	   object {
	    bond_1
	    pigment{color Color_H}
	    scale <0.546246,1.0000,1.0000>
	    rotate <0.0000,0.0000,202.707>
	    rotate <0.0000,74.6723,0.0000>
	    translate mol_0_pos_8
	   }
	  }
	 }

#declare mol_0_bond7 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_C3}
	    scale <0.5469,1.0000,1.0000>
	    rotate <0.0000,0.0000,-63.5861>
	    rotate <0.0000,-15.7148,0.0000>
	    translate mol_0_pos_2
	   }
	   object {
	    bond_1
	    pigment{color Color_H}
	    scale <0.5469,1.0000,1.0000>
	    rotate <0.0000,0.0000,116.414>
	    rotate <0.0000,-15.7148,0.0000>
	    translate mol_0_pos_9
	   }
	  }
	 }

#declare mol_0_bond8 = object {
	  union {
	   object {
	    bond_1
	    pigment{color Color_O3}
	    scale <0.494853,1.0000,1.0000>
	    rotate <0.0000,0.0000,-34.9326>
	    rotate <0.0000,160.198,0.0000>
	    translate mol_0_pos_5
	   }
	   object {
	    bond_1
	    pigment{color Color_HO}
	    scale <0.494853,1.0000,1.0000>
	    rotate <0.0000,0.0000,145.067>
	    rotate <0.0000,160.198,0.0000>
	    translate mol_0_pos_10
	   }
	  }
	 }

#end // (CST-Bonds)


//All atoms of molecule mol_0
#ifdef (TRANS)
#declare mol_0_atoms = merge {
#else
#declare mol_0_atoms = union {
#end //(End of TRANS)
	  object{mol_0_atom1}
	  object{mol_0_atom2}
	  object{mol_0_atom3}
	  object{mol_0_atom4}
	  object{mol_0_atom5}
	  object{mol_0_atom6}
	  object{mol_0_atom7}
	  object{mol_0_atom8}
	  object{mol_0_atom9}
	  object{mol_0_atom10}
	 }

//Bonds only needed for ball and sticks or capped sticks models
#if (BAS | CST)
#declare mol_0_bonds = union {
	  object{mol_0_bond0}
	  object{mol_0_bond1}
	  object{mol_0_bond2}
	  object{mol_0_bond3}
	  object{mol_0_bond4}
	  object{mol_0_bond5}
	  object{mol_0_bond6}
	  object{mol_0_bond7}
	  object{mol_0_bond8}
	 }
#end


//Definition of molecule mol_0
#if (SPF)
#declare mol_0 = object{
	  mol_0_atoms
#else
#declare mol_0 = union {
	  object{mol_0_atoms}
#if (BAS | CST)//(Not really needed at moment!)
#if (TRANS)
	  difference {
	   object{mol_0_bonds}
	   object{mol_0_atoms}
	  }
#else
	  object{mol_0_bonds}
#end //(End of TRANS)
#end //(End of (BAS|CST))
#end //(End of SPF)
//	  bounded_by {
//	   box {
//	    <-3,-3.96115,-3.98324>
//	    <7.1496,4.53232,5.12556>
	 }

//Center of molecule mol_0 (bounding box)
#declare mol_0_center = <-2.0748,-0.285584,-0.57116>;
