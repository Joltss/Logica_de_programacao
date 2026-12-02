# Logica_de_programacao
conteúdo do curso de logica de programação no IJCPM-Riomar-Kennedy
# corinthians
# COMANDOS INICIAS DO GIT :O

## CLONAR
git clone 
<!-- para colar o caminho do repositorio
use [shift] + [insert] -->

## PRIMEIRA CONEXÃO O USUARIO DO REPOSITORIO
git config --global user.email "joaopedrobarros1103@gmail.com"
git config --global user.name "Joltss"

<!-- É importante estar conectado no github para o sistema permitir a atualização. -->

## ROTINA PARA ATUALIZAR O REPERTÓRIO
git add .
git commit -m "nome da atualização"
git push 

##  ROTINA PARA ATUALIZAR O LOCAL (DOWNLOAD)
git pull origin main 

<!-- o main é a brach principal do reporsitorio -->

## USO DE BRANCH
git branch
<!--lista as branchs(ramos da arvore principal) -->

git switch -c nomenovabrach
<!-- cria uma branch-->

git switch nomedabranch
<!--para mudar de branch-->

git push -u origin nomedabranch
<!-- sempre na primeira vez,depois só use o git push-->
