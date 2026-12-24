# Genera order-confirmation.liquid. Los recomendados van con id de producto, para no depender del título.
C='https://cdn.shopify.com/s/files/1/1055/4943/1161/files/'
R=[('16072287945081','Mireia · Blusa de encaje con escote en V','mireia','spp_shopify20261202141624_ab1034d7931862ce0bc852f3da31015d_ea58b599-c797-49f0-b187-c29ec70242f4_709f1d93-44bc-46a8-99ec-5f6360c913bc_e8dbf09a-2bfd-4ebc-a699-02f1d3ff08b6.jpg?v=1797526561',3499,5499),
('16012917473657','Ivana · Vestido largo de pedrería dorado','ivana','ottilie-maxi-dress-gold-dress-babyboo-fashion-1209443852_e8407f05-ea9c-4930-b278-8e665e4a0b50.jpg?v=1795878951',6299,7999),
('16012916031865','Macarena · Vestido largo efecto ante marrón','marceline-vestido-largo-marron-cinturon','ace6c3ee-d6bb-4296-94da-a3e391c59835_3ea59a5d-6211-430e-9c83-67134c2afd01.jpg?v=1795878913',7599,15090),
('16082601574777','Eider · Mono pijama de peluche con corazones y orejitas de osito','eider-mono-pijama-de-peluche-con-corazones-y-orejitas-de-osito','teddy-heart-pink-plush-onesie-model-7-5-three-quarter-back.jpg?v=1797792225',4499,7999),
('16089955369337','Zaira · Jersey de hombros descubiertos con lentejuelas','zaira','zaira-1.jpg?v=1798059161',4999,7499),
('16089934496121','Olaia · Jersey suave con escote de encaje','olaia','olaia-1.jpg?v=1798058863',4999,7999),
('16092212789625','Judith · Vestido corto con cuerpo de encaje','judith','7E99599A-B75D-4DFA-AF9A-AB319F52639E.jpg?v=1798113198',4999,0),
('16088405934457','Samira · Conjunto de leopardo de top y pantalón acampanado','samira','4_a8cf9ea3-62e6-446b-94fe-95cb51deb990.jpg?v=1798029148',3499,7999)]
rec='\n'.join(f'{i}|{t}|https://inesolmedo.com/products/{h}|{C}{f}&width=520&height=650&crop=center|{p}|{a}~~' for i,t,h,f,p,a in R)
t=open('plantilla.txt').read().replace('@@REC@@',rec)
open('order-confirmation.liquid','w').write(t)
