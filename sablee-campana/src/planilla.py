from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
wb=Workbook()
BR="4A2F1E";GOLD="B88A44";CREAM="F6EEDF"
hf=Font(bold=True,color="FFF7E8");hfill=PatternFill("solid",fgColor=BR)
inp=PatternFill("solid",fgColor="FFF9EC");thin=Side(style="thin",color="D9C09A");bd=Border(left=thin,right=thin,top=thin,bottom=thin)
def head(ws,row,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row,i,c);x.font=hf;x.fill=hfill;x.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center");x.border=bd
# Config
cf=wb.active;cf.title="Config"
cf["A1"]="Configuración (editá lo que haga falta)";cf["A1"].font=Font(bold=True,size=14,color=BR)
cf["A3"]="Precio de lanzamiento (ARS)";cf["B3"]=9990
cf["A5"]="Variedades";cf["A5"].font=Font(bold=True)
for i,v in enumerate(["Con chips de chocolate","Con frutos secos y pasas","Otra / no definida"],6):cf.cell(i,1,v)
cf["C5"]="Estados";cf["C5"].font=Font(bold=True)
estados=["1-Consulta","2-Reserva (esperando seña/pago)","3-Pedido confirmado","4-Entregado","Perdido"]
for i,v in enumerate(estados,6):cf.cell(i,3,v)
cf["E5"]="Canales";cf["E5"].font=Font(bold=True)
for i,v in enumerate(["Instagram - mensaje privado","Instagram - respuesta a historia","WhatsApp","WhatsApp - estado","Comentario en publicación","Conocido / boca a boca"],6):cf.cell(i,5,v)
cf["G5"]="Piezas";cf["G5"].font=Font(bold=True)
for i,v in enumerate(["D1 Feed lanzamiento","D1 Historias","D2 Encuesta chocolate","D3 Feed/Reel detalles","D4 Historias pedidos","Reel lanzamiento","Estado WhatsApp","Orgánico / sin pieza"],6):cf.cell(i,7,v)
for c,w in zip("ACEG",[34,34,34,26]):cf.column_dimensions[c].width=w
cf.column_dimensions["B"].width=14
# Consultas
ws=wb.create_sheet("Consultas",0)
cols=["Nº","Fecha","Canal","Pieza de origen","Nombre","Contacto (IG/WhatsApp)","Variedad","Cantidad","Estado","Monto ($)","Seña pagada ($)","Saldo ($)","Entrega (retiro/envío)","Fecha de entrega","Próximo seguimiento","Notas"]
head(ws,1,cols);ws.row_dimensions[1].height=34
N=300
for r in range(2,N+2):
    ws.cell(r,1,r-1)
    ws.cell(r,10,f'=IF(AND(H{r}<>"",I{r}<>"Perdido"),H{r}*Config!$B$3,"")')
    ws.cell(r,12,f'=IF(J{r}="","",J{r}-N(K{r}))')
    for c in range(1,17):
        ws.cell(r,c).border=bd
        if c not in(1,10,12):ws.cell(r,c).fill=inp
    ws.cell(r,2).number_format="dd/mm/yyyy";ws.cell(r,14).number_format="dd/mm/yyyy";ws.cell(r,15).number_format="dd/mm/yyyy"
    for c in(10,11,12):ws.cell(r,c).number_format='"$"#,##0'
def dv(f,col):
    d=DataValidation(type="list",formula1=f,allow_blank=True);ws.add_data_validation(d);d.add(f"{col}2:{col}{N+1}")
dv("=Config!$E$6:$E$11","C");dv("=Config!$G$6:$G$13","D");dv("=Config!$A$6:$A$8","G");dv("=Config!$C$6:$C$10","I")
for c,w in zip("ABCDEFGHIJKLMNOP",[5,12,26,24,20,24,24,10,30,12,14,12,22,14,16,40]):ws.column_dimensions[c].width=w
ws.freeze_panes="E2"
ws.conditional_formatting.add(f"I2:I{N+1}",CellIsRule(operator="equal",formula=['"3-Pedido confirmado"'],fill=PatternFill("solid",bgColor="CFE3C8")))
ws.conditional_formatting.add(f"I2:I{N+1}",CellIsRule(operator="equal",formula=['"Perdido"'],fill=PatternFill("solid",bgColor="F0CFCB")))
# Métricas diarias
m=wb.create_sheet("Métricas diarias",1)
m["A1"]="Seguimiento diario (cargá a la noche, 5 minutos)";m["A1"].font=Font(bold=True,size=14,color=BR)
head(m,3,["Indicador","Día 1 - Mié 9/12","Día 2 - Jue 10/12","Mantenimiento 11 al 16/12","Mantenimiento 17/12 en adelante","Total / promedio"])
m["A2"]="Fecha →"
for i,c in enumerate("BCDE"):m[f"{c}2"].number_format="dd/mm";m[f"{c}2"].fill=inp
inds=[("Alcance publicación feed",),("Reproducciones del Reel",),("Visualizaciones de historias (promedio)",),("Respuestas a historias / votos encuesta",),("Visitas al perfil",),("Clics en WhatsApp",),("Consultas recibidas (DM + WhatsApp)",),("Pedidos confirmados",),("Ventas concretadas ($)",)]
for i,(n,) in enumerate(inds,4):
    m.cell(i,1,n)
    for c in range(2,6):m.cell(i,c).fill=inp;m.cell(i,c).border=bd
    if n.startswith("Visualizaciones"):m.cell(i,6,f"=IFERROR(AVERAGE(B{i}:E{i}),\"\")")
    else:m.cell(i,6,f"=SUM(B{i}:E{i})")
    m.cell(i,6).font=Font(bold=True)
m["A14"]="Tasas (se calculan solas)";m["A14"].font=Font(bold=True,color=GOLD)
tasas=[("Consultas por cada 100 visitas al perfil","=IFERROR(F10/F8*100,\"\")"),("Pedidos confirmados / consultas","=IFERROR(F11/F10,\"\")"),("Ticket promedio ($)","=IFERROR(F12/F11,\"\")")]
for i,(n,f) in enumerate(tasas,15):
    m.cell(i,1,n);m.cell(i,6,f)
m["F16"].number_format="0%";m["F17"].number_format='"$"#,##0';m["F15"].number_format="0.0"
for r in range(4,13):
    if "$" in m.cell(r,1).value:
        for c in range(2,7):m.cell(r,c).number_format='"$"#,##0'
m.column_dimensions["A"].width=44
for c in "BCDEF":m.column_dimensions[c].width=20
m["A19"]="Indicador principal: pedidos confirmados. Alcance y vistas sirven para entender de dónde vienen, no para medir si la campaña funcionó."
m["A19"].font=Font(italic=True,color="6B4630")
# Resumen
rs=wb.create_sheet("Resumen",2)
rs["A1"]="Resumen automático (viene de la hoja Consultas)";rs["A1"].font=Font(bold=True,size=14,color=BR)
C=f"Consultas!$I$2:$I${N+1}"
rows=[("Total de consultas registradas",f'=COUNTA(Consultas!$E$2:$E${N+1})+COUNTBLANK(Consultas!$E$2:$E${N+1})*0-COUNTBLANK(Consultas!$E$2:$E${N+1})*0'),
("Reservas (esperando seña/pago)",f'=COUNTIF({C},"2-Reserva*")'),
("Pedidos confirmados",f'=COUNTIF({C},"3-*")+COUNTIF({C},"4-*")'),
("Perdidos",f'=COUNTIF({C},"Perdido")'),
("Unidades confirmadas",f'=SUMIFS(Consultas!$H$2:$H${N+1},{C},"3-*")+SUMIFS(Consultas!$H$2:$H${N+1},{C},"4-*")'),
("Ventas confirmadas ($)",f'=SUMIFS(Consultas!$J$2:$J${N+1},{C},"3-*")+SUMIFS(Consultas!$J$2:$J${N+1},{C},"4-*")'),
("Seña/pagos recibidos ($)",f'=SUM(Consultas!$K$2:$K${N+1})'),
("Tasa consulta → pedido confirmado",'=IFERROR(B5/B3,"")')]
rs["B3"]=None
for i,(n,f) in enumerate(rows,3):
    rs.cell(i,1,n);rs.cell(i,2,f)
rs["B3"]=f'=COUNTA(Consultas!$E$2:$E${N+1})'
rs["B8"].number_format='"$"#,##0';rs["B9"].number_format='"$"#,##0';rs["B10"].number_format="0%"
rs["A12"]="¿Qué variedad pide más? (consultas no perdidas)";rs["A12"].font=Font(bold=True,color=GOLD)
for i,r in enumerate(range(6,9),13):
    rs.cell(i,1,f"=Config!A{r}");rs.cell(i,2,f'=COUNTIFS(Consultas!$G$2:$G${N+1},A{i},{C},"<>Perdido")')
rs["A17"]="¿Qué pieza trae más consultas?";rs["A17"].font=Font(bold=True,color=GOLD)
for i,r in enumerate(range(6,14),18):
    rs.cell(i,1,f"=Config!G{r}");rs.cell(i,2,f'=COUNTIF(Consultas!$D$2:$D${N+1},A{i})')
rs.column_dimensions["A"].width=48;rs.column_dimensions["B"].width=16
wb.save("../Planilla_seguimiento_Sablee_Edicion01.xlsx")
