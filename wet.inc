// Curbside train and the moving sodium lights reflected in a compound lens
if((mat==31 || mat==32) && texture[10].data){
 float ix=mat==32 ? u:1-u;
 float px=(ix-.52f)*1.44f;
 float py=(v-.53f)*.95f+.39f*(.51f-u);
 float h=1+.37f*(px*px+py*py);
 float r=ss(1-8*fabsf(u-.5f))*.09f;
 float fall=ss((tim-.38f)*1.48f);
 float X=.46f+h*px+.084f*tim+(mat==31?.13f:-.024f);
 float Y=.485f+py*h-.065f*tim;
 V plate=texture[10].get(X,Y);
 float gleam=ss(2.f-18*fabsf(.64f*ix+.27f*v-.29f-.63f*tim));
 float rim=ss(.68f-(.5f-abs(.5f-v))*6.48f);
 V sugar=mix(V{236,254,255},V{200,227,255},ss(n.x+.31f));
 V c=mix(plate*1.25f+V{11,29,33},sugar,sat(.06f+.65f*fall+.18f*(mat==31)+rim+.23f*gleam));
 c=c+V{255,225,210}*ss(1-abs(v-.2f-u*.11f+.08f*tim)*65)*.34f;
 return c+mix(V{39,141,247},V{211,64,125},ss(side))*ss(.68f-15*min(u,1-u));
}
