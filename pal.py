from fpl import *
fpl = Fpl()

haaland = Haaland()
#haaland.stats()
salah = Salah()
#salah.stats()
sarr = Sarr()
#sarr.stats()
palmer = Palmer()
#palmer.stats()
wissa = Wissa()
#wissa.stats()
solanke = Solanke()
#solanke.stats()
bruno = Bruno()
#bruno.stats()
isak = Isak()
#isak.stats()
cunha = Cunha()
#cunha.stats()
pedro = Pedro()
#pedro.stats()
mbeumo = Mbeumo()
#mbeumo.stats()
rogers = Rogers()
#rogers.stats()
amad = Amad()
#amad.stats()
havertz = Havertz()
#havertz.stats()
rogers = Rogers()
#rogers.stats()
foden = Foden()
#foden.stats()
gordon = Gordon()
#gordon.stats()
gakpo = Gakpo()
#gakpo.stats()
marti = Martinelli()
mateta = Mateta()
#mateta.stats()
watkins = Watkins()
#watkins.stats()
kluivert = Kluivert()
#kluivert.stats()
beto = Beto()
#beto.stats()
bowen = Bowen()
#bowen.stats()
wood = Wood()
#wood.stats()
marmu = Marmu()
#marmu.stats()
eva = Evanilson()
eva.stats()
pedro = Pedro()
#pedro.stats()
eze = Eze()
#eze.stats()
semenyo = Semenyo()
#semenyo.stats()
gibbs = Gibbs()
#gibbs.stats()
elanga = Elanga()
mitoma = Mitoma()
#mitoma.stats()
marti = Martinelli()
saka = Saka()
#saka.stats()
schade = Schade()
wirtz = Wirtz()
#wirtz.stats()
foden = Foden()
ndiaye = Ndiaye()
#ndiaye.stats()
woltemade = Woltemade()
#woltemade.stats()
grealish = Grealish()
#pedro.stats()
gyokeres = Gyokeres()
sesko = Sesko()
#sesko.stats()
ekitike = Ekitike()
ri = Richarlison()
#ri.stats()
rutter = Rutter()
rei = Reijnders()
#rei.stats()
kudus = Kudus()
dango = Dango()
#dango.stats()
schade = Schade()
anthony = Anthony()
#anthony.stats()
enzo = Enzo()
dew = Dewsbury_Hall()
paqueta = Paqueta()
#paqueta.stats()
xavi = Xavi()
minteh = Minteh()
thiago = Thiago()

#TOP
#HAALAND   10 M * 10 [* * * * * * * * * *]
#MATETA    10   * 2  [- - - - - - - * - *]
#WOOD      10 M * 5  [* - * - - * - * - *]
#SARR      10 M * 8  [- * - * * * * * * *]
#EVA       10   * 5  [* - * - - * - * - *]

#2
#SAKA      10 M * 10 [* * * * * * * * * *]
#FODEN     10   * 1  [- - - - - - - - - *]
#PALMER    10   * 6  [* - * - - * * - * *]
#SALAH     10   * 10 [* * * * * * * * * *]
#ENZO      10   * 2  [- - - - - - - - * *]

#3
#REI       10   * 1  [- - - - - - - - - *]
#RUTTER    10   * 1  [- - - - - - - - - *]
#ISAK      10   * 9  [* * * * * * - * * *]
#EZE       10   * 8  [* * * * * * * * - *]
#BRUNO     10 M * 6  [* - * - * - * - * *]

#4
#NDIAYE    10   * 0  [- - - - - - - - - -]
#GORDON    10 M * 3  [- * - - - - - * * -]
#MINTEH    10   * 0  [- - - - - - - - - -]
#ANTHONY   10   * 2  [- - - - * - - * - -]
#MITOMA    10   * 1  [- * - - - - - - - -]

#5
#EKITIKE   10   * 5  [- * - * * - * * - -]
#PEDRO     10   * 5  [* - * - - * * - * -]
#PAQUETA   10   * 0  [- - - - - - - - - -]
#RI        10   * 0  [- - - - - - - - - -]
#KUDUS     10   * 0  [- - - - - - - - - -]

#6
#GREALISH  10   * 0  [- - - - - - - - - -]
#GIBBS     10   * 0  [- - - - - - - - - -]
#CUNHA     10   * 1  [- - - - * - - - - -]
#THIAGO    10   * 1  [- - - - - - - - * -]
#MBEUMO    10 M * 9  [* * * * * * * - * -]

#7
#GYOKERES  10   * 5  [- - - * * - * - * -]
#DANGO     10   * 3  [- - - - - * * - * -]
#GAKPO     10   * 2  [* * - - - - - - - -]
#BOWEN     10   * 2  [* - - - - - - - - -]
#KLUIVERT  10   * 1  [- - - - - * - - - -]

#8
#SEMENYO   10   * 0  [- - - - - - - - - -]
#XAVI      10   * 0  [- - - - - - - - - -]
#WOLTEMADE 10   * 1  [- - - - - - - - * -]
#SESKO     10   * 0  [- - - - - - - - - -]
#AMAD      10   * 4  [* - * - * - * - - -]

#9
#WIRTZ     10   * 6  [* * * * * - - * - -]
#WATKINS   10   * 1  [* - - - - - - - - -]
#DEW       10   * 0  [- - - - - - - - - -]
#SCHADE    10   * 0  [- - - - - - - - - -]
#ROGERS    10   * 0  [- - - - - - - - - -]

fpl.compare(mbeumo, saka)

defenders = get_defenders()
print()
for i, (key, value) in enumerate(sorted(defenders.items(), key=lambda x: x[1]),1):
    pass
    #print(f'{i:02d}. {key}: {value:.01f}')

#9
#TOP: 13/27  ==  0.48
#2  : 17/31  ==  0.54
#3  : 6/31   ==  0.19
#4  : 12/33  ==  0.36
#5  : 9/34   ==  0.26
#6  : 8/37   ==  0.22
#7  : 8/31   ==  0.26
#8  : 11/37  ==  0.30
#9  : 8/34   ==  0.24

