// =======================================================
// CATÁLOGO CENTRAL DE MÁQUINAS - AGROGIRO
// Edite, adicione ou remova máquinas APENAS neste arquivo.
// O index.html e todas as páginas de marcas/categorias
// são atualizados automaticamente.
// =======================================================

const maquinas = [
    {
        "id": 1,
        "nome": "Trator John Deere 8270R (Transmissão e motor revisados em 2026) - Único dono",
        "marca": "John Deere",
        "ano": 2018,
        "horas": 18967,
        "preco_anterior": 610000,
        "preco": 580000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "imagens/JD 8270r-01.jpg.jpg",
            "imagens/JD 8270r-02.jpg.jpg",
            "imagens/JD 8270r-03.jpg.jpg",
            "imagens/JD 8270r-04.jpg.jpg",
            "imagens/JD 8270r-05.jpg.jpg",
            "imagens/JD 8270r-06.jpg.jpg",
            "imagens/JD 8270r-07.jpg.jpg",
            "imagens/JD 8270r-08.jpg.jpg",
            "imagens/JD 8270r-09.jpg.jpg",
            "imagens/JD 8270r-10.jpg.jpg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 2,
        "nome": "Pulverizador Uniport 2500 Star - 24 metros de barra (Único dono)",
        "marca": "Jacto",
        "ano": 2013,
        "horas": 2200,
        "preco": 420000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Uniport 2500-01.jpeg.jpeg",
            "imagens/Uniport 2500-02.jpeg.jpeg",
            "imagens/Uniport 2500-03.jpeg.jpeg",
            "imagens/Uniport 2500-04.jpeg.jpeg",
            "imagens/Uniport 2500-05.jpeg.jpeg",
            "imagens/Uniport 2500-06.jpeg.jpeg",
            "imagens/Uniport 2500-07.jpeg.jpeg",
            "imagens/Uniport 2500-08.jpeg.jpeg",
            "imagens/Uniport 2500-09.jpeg.jpeg",
            "imagens/Uniport 2500-10.jpeg.jpeg",
            "imagens/Uniport 2500-11.jpeg.jpeg",
            "imagens/Uniport 2500-12.jpeg.jpeg",
            "imagens/Uniport 2500-13.jpeg.jpeg",
            "imagens/Uniport 2500-14.jpeg.jpeg",
            "imagens/Uniport 2500-15.jpeg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 3,
        "nome": "Trator Valtra BH 194 HiTech (Único dono) ",
        "marca": "Valtra",
        "ano": 2019,
        "horas": 3800,
        "preco_anterior": 420000,
        "preco": 400000,
        "local": "Região de Taquarituba-SP",
        "imagens": [
            "imagens/Valtra BH 194-04.jpeg.jpeg",
            "imagens/Valtra BH 194-05.jpeg.jpeg",
            "imagens/Valtra BH 194-03.jpeg.jpeg",
            "imagens/Valtra BH 194-02.jpeg.jpeg",
            "imagens/Valtra BH 194-01.jpeg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 5,
        "nome": "Trator Massey Ferguson 4707 (Tração central - Reversor Eletro-hidráulico - Super Redutor - Único dono) ",
        "marca": "Massey Ferguson",
        "ano": 2023,
        "horas": 1880,
        "preco": 225000,
        "local": "Região de Duartina-SP",
        "imagens": [
            "imagens/Massey Fergunson 4707-2023-05.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-07.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-08.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-11.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-01.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-02.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-03.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-04.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-06.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-09.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-10.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-12.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-13.jpg.jpeg",
            "imagens/Massey Fergunson 4707-2023-14.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 6,
        "nome": "Pulverizador Uniport 3030 - 32 metros de barra (Sistema Bico a Bico)",
        "marca": "Jacto",
        "ano": 2021,
        "horas": 3000,
        "preco": 1030000,
        "local": "Região de Inubia Paulista-SP",
        "imagens": [
            "imagens/Uniport 3030-01.jpg.jpeg",
            "imagens/Uniport 3030-02.jpg.jpeg",
            "imagens/Uniport 3030-03.jpg.jpeg",
            "imagens/Uniport 3030-04.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 40,
        "nome": "Trator Massey Ferguson 292 Advanced",
        "marca": "Massey Ferguson",
        "ano": 2004,
        "horas": 3700,
        "preco": 136000,
        "local": "Região de Itaporanga-SP",
        "imagens": [
            "imagens/Massey Fergunson 292-01.jpg.jpeg",
            "imagens/Massey Fergunson 292-02.jpg.jpeg",
            "imagens/Massey Fergunson 292-03.jpg.jpeg",
            "imagens/Massey Fergunson 292-04.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 41,
        "nome": "Trator New Holland TM135 - Tração 4x4",
        "marca": "New Holland",
        "ano": 2008,
        "horas": 12700,
        "preco": 135000,
        "local": "Região de Cambé-PR",
        "imagens": [
            "imagens/New Holland TM135-01.jpg.jpeg",
            "imagens/New Holland TM135-02.jpg.jpeg",
            "imagens/New Holland TM135-03.jpg.jpeg",
            "imagens/New Holland TM135-04.jpg.jpeg",
            "imagens/New Holland TM135-05.jpg.jpeg",
            "imagens/New Holland TM135-06.jpg.jpeg",
            "imagens/New Holland TM135-07.jpg.jpeg",
            "imagens/New Holland TM135-08.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 42,
        "nome": "Trator Massey Ferguson 7318 - Tração 4x4 - 180cv",
        "marca": "Massey Ferguson",
        "ano": 2024,
        "horas": 1200,
        "preco": 450000,
        "local": "Região de São Pedro dos Ferros-MG",
        "imagens": [
            "imagens/Massey Ferguson 7318.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 43,
        "nome": "Super Carregadeira SC 800 - BELL C Cabine Aberta",
        "marca": "Implanor",
        "ano": 2024,
        "horas": 2031,
        "preco": 350000,
        "local": "Região de São Pedro dos Ferros-MG",
        "imagens": [
            "imagens/Super carregadeira SC 800-02.jpg.jpeg",
            "imagens/Super carregadeira SC 800-01.jpg.jpeg",
            "imagens/Super carregadeira SC 800-03.jpg.jpeg",
            "imagens/Super carregadeira SC 800-04.jpg.jpeg",
            "imagens/Super carregadeira SC 800-05.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 7,
        "nome": "Trator Valtra A850 (Único Dono)",
        "marca": "Valtra",
        "ano": 2012,
        "horas": 6500,
        "preco": 105000,
        "local": "Região de Itaporanga-SP",
        "imagens": [
            "imagens/Valtra A850-2.jpg.jpeg",
            "imagens/Valtra A850-3.jpg.jpeg",
            "imagens/Valtra A850-4.jpg.jpeg",
            "imagens/Valtra A850-6.jpg.jpeg",
            "imagens/Valtra A850-1.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 9,
        "nome": "Trator TS 110  - New Holland (Com Reversor)",
        "marca": "New Holland",
        "ano": 2004,
        "horas": 11400,
        "preco": 100000,
        "local": "Região de Santa Cruz do Rio Pardo-SP",
        "imagens": [
            "imagens/TratorTS110-1.jpg.jpeg",
            "imagens/TratorTS110-2.jpg.jpeg",
            "imagens/TratorTS110-3.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 10,
        "nome": "Colheitadeira John Deere S440 + Plataforma de Corte 625F - 25 Pés (Colhedora de Soja) - Único dono",
        "marca": "John Deere",
        "ano": 2017,
        "horas": 3186,
        "preco_anterior": 540000,
        "preco": 500000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/ColhedoraS440_05.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_01.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_02.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_03.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_04.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_06.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_07.jpg.jpeg",
            "Cliente Raphael/ColhedoraS440_08.jpg.jpeg",
            "Cliente Raphael/Plataforma625F_1.jpg.jpeg"
        ],
        "tipo": "Colhedoras",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 11,
        "nome": "Pulverizador Jacto Condor 800 - 14 metros de barra (Elétrico eletrônico, 4 sessões)",
        "marca": "Jacto",
        "ano": 2024,
        "preco_anterior": 70000,
        "preco": 65000,
        "local": "Região de Marília-SP",
        "imagens": [
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_1.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_2.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_3.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_4.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_5.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_6.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_7.jpg.jpeg",
            "Cliente_Douglas/Pulverizador Jacto_Condor 800_8.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 14,
        "nome": "Plantadora Adubadora de Soja COP CA 9/9",
        "marca": "Tatu Marchesan",
        "ano": 2019,
        "preco_anterior": 165000,
        "preco": 155000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97291-PLANTADORA ADUBADORA DE SOJA COP CA 99-1.jpg.jpeg",
            "Cliente Raphael/97291-PLANTADORA ADUBADORA DE SOJA COP CA 99-2.jpg.jpeg",
            "Cliente Raphael/97291-PLANTADORA ADUBADORA DE SOJA COP CA 99-3.jpg.jpeg",
            "Cliente Raphael/97291-PLANTADORA ADUBADORA DE SOJA COP CA 99-4.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 15,
        "nome": "CARREGADEIRA CBT 8060 4X4",
        "marca": "CBT",
        "ano": 1990,
        "horas": 2477,
        "preco_anterior": 110000,
        "preco": 105000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/CarregaderiaCBT8060-2477h_1.jpg.jpg",
            "Cliente Raphael/CarregaderiaCBT8060-2477h_2.jpg.jpg",
            "Cliente Raphael/CarregaderiaCBT8060-2477h_3.jpg.jpg",
            "Cliente Raphael/CarregaderiaCBT8060-2477h_4.jpg.jpg",
            "Cliente Raphael/CarregaderiaCBT8060-2477h_5.jpg.jpg",
            "Cliente Raphael/CarregaderiaCBT8060-2477h_6.jpg.jpg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 16,
        "nome": "Plantadeira de Cana TT 8022BT (Automatizada)",
        "marca": "TT do Brasil",
        "ano": 2023,
        "preco_anterior": 430000,
        "preco": 415000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97319-PLANTADEIRA CANA TT 8022BT-1.jpg.jpeg",
            "Cliente Raphael/97319-PLANTADEIRA CANA TT 8022BT-2.jpg.jpeg",
            "Cliente Raphael/97319-PLANTADEIRA CANA TT 8022BT-3.jpg.jpeg",
            "Cliente Raphael/97319-PLANTADEIRA CANA TT 8022BT-4.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 17,
        "nome": "Plantadeira de Cana TT 8022 (Automatizada)",
        "marca": "TT do Brasil",
        "ano": 2020,
        "preco_anterior": 375000,
        "preco": 350000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97311-PLANTADEIRA DE CANA  TT 8022-1.jpg.jpeg",
            "Cliente Raphael/97311-PLANTADEIRA DE CANA  TT 8022-2.jpg.jpeg",
            "Cliente Raphael/97311-PLANTADEIRA DE CANA  TT 8022-3.jpg.jpeg",
            "Cliente Raphael/97311-PLANTADEIRA DE CANA  TT 8022-4.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 18,
        "nome": "Plantadeira de Cana DMB",
        "marca": "DMB",
        "ano": 2009,
        "preco_anterior": 270000,
        "preco": 260000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97150-PLANTADEIRA DE CANA DMB_1.jpg.jpeg",
            "Cliente Raphael/97150-PLANTADEIRA DE CANA DMB_2.jpg.jpeg",
            "Cliente Raphael/97150-PLANTADEIRA DE CANA DMB_3.jpg.jpeg",
            "Cliente Raphael/97150-PLANTADEIRA DE CANA DMB_4.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 19,
        "nome": "TRANSBORDO SE 10500",
        "marca": "Sermag",
        "ano": 2011,
        "preco": 40000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97181-TRANSBORDO SE 10500 - 1.jpg.jpeg",
            "Cliente Raphael/97181-TRANSBORDO SE 10500 - 2.jpg.jpeg",
            "Cliente Raphael/97181-TRANSBORDO SE 10500 - 3.jpg.jpeg",
            "Cliente Raphael/97181-TRANSBORDO SE 10500 - 4.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 20,
        "nome": "CARRETA SULCADORA TORTA 150MM",
        "marca": "CARDEROLI",
        "ano": 2023,
        "preco_anterior": 130000,
        "preco": 125000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97122-CARRETA SULCADORA TORTA150MM_1.jpg .jpeg",
            "Cliente Raphael/97122-CARRETA SULCADORA TORTA150MM_2.jpg .jpeg",
            "Cliente Raphael/97122-CARRETA SULCADORA TORTA150MM_3.jpg .jpeg",
            "Cliente Raphael/97122-CARRETA SULCADORA TORTA150MM_4.jpg .jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 21,
        "nome": "Plantadeira Valtra Hitech 11 linhas - Espaçamento 0,6m (60cm) ",
        "marca": "Valtra",
        "ano": 2012,
        "preco": 110000,
        "local": "Região de Marília-SP",
        "imagens": [
            "imagens/Plantadeira-Valtra-01.jpg.jpg",
            "imagens/Plantadeira-Valtra-02.jpg.jpg",
            "imagens/Plantadeira-Valtra-03.jpg.jpg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 22,
        "nome": "DISTRIBUIDOR DE FERTILIZANTES IPACOL DFD 1300",
        "marca": "IPACOL",
        "ano": 2020,
        "preco": 10000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97313-DISTRIBUIDOR DE FERTILIZANTES IPACOL DFD 1300-1.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 23,
        "nome": "DISTRIBUIDOR DE TORTA DAMASCENO",
        "marca": "DAMASCENO",
        "ano": 2005,
        "preco": 28000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/97078-CARRETA DISTR TORTA DAMASCENO_1.jpg.jpeg",
            "Cliente Raphael/97078-CARRETA DISTR TORTA DAMASCENO_2.jpg.jpeg",
            "Cliente Raphael/97078-CARRETA DISTR TORTA DAMASCENO_3.jpg.jpeg",
            "Cliente Raphael/97078-CARRETA DISTR TORTA DAMASCENO_4.jpg.jpeg",
            "Cliente Raphael/97078-CARRETA DISTR TORTA DAMASCENO_5.jpg.jpeg",
            "Cliente Raphael/97078-CARRETA DISTR TORTA DAMASCENO_6.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 24,
        "nome": "Arado Aiveca 4 bicos - Tatu Marchesan ",
        "marca": "Tatu Marchesan",
        "ano": 2023,
        "preco": 16000,
        "local": "Região de Marília-SP",
        "imagens": [
            "Cliente_Douglas/Arado 4 bicos_marchesan_1.jpg.jpeg",
            "Cliente_Douglas/Arado 4 bicos_marchesan_2.jpg.jpeg",
            "Cliente_Douglas/Arado 4 bicos_marchesan_3.jpg.jpeg",
            "Cliente_Douglas/Arado 4 bicos_marchesan_4.jpg.jpeg",
            "Cliente_Douglas/Arado 4 bicos_marchesan_5.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 25,
        "nome": "Arado Aiveca 3 bicos - Tatu Marchesan ",
        "marca": "Tatu Marchesan",
        "ano": 2023,
        "preco": 14000,
        "local": "Região de Marília-SP",
        "imagens": [
            "Cliente_Douglas/Arado 3 bicos_marchesan_3.jpg.jpeg",
            "Cliente_Douglas/Arado 3 bicos_marchesan_2.jpg.jpeg",
            "Cliente_Douglas/Arado 3 bicos_marchesan_1.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 26,
        "nome": "Arrancadeira de Mandioca e Batata ",
        "marca": "CLK",
        "ano": 2025,
        "preco_anterior": 45000,
        "preco": 42000,
        "local": "Região de Marília-SP",
        "imagens": [
            "Cliente_Douglas/Arrancadeira de mandioca_1.jpg.jpeg",
            "Cliente_Douglas/Arrancadeira de mandioca_2.jpg.jpeg",
            "Cliente_Douglas/Arrancadeira de mandioca_3.jpg.jpeg",
            "Cliente_Douglas/Arrancadeira de mandioca_4.jpg.jpeg",
            "Cliente_Douglas/Arrancadeira de mandioca_5.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 27,
        "nome": "Trator Valtra A52s (57cv)",
        "marca": "Valtra",
        "ano": 2022,
        "horas": 898,
        "preco": 124000,
        "local": "Região de Itaporanga-SP",
        "imagens": [
            "imagens/Valtra A52s.01.jpg.jpg",
            "imagens/Valtra A52s.02.jpg.jpg",
            "imagens/Valtra A52s.03.jpg.jpg",
            "imagens/Valtra A52s.04.jpg.jpg",
            "imagens/Valtra A52s.05.jpg.jpg",
            "imagens/Valtra A52s.06.jpg.jpg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 28,
        "nome": "Trator Valtra BM 125 (Cabine Original) ",
        "marca": "Valtra",
        "ano": 2013,
        "horas": 9853,
        "preco": 150000,
        "local": "Região de Santa Cruz do Rio Pardo-SP",
        "imagens": [
            "imagens/Valtra BM125-1.jpg.jpeg",
            "imagens/Valtra BM125-2.jpg.jpeg",
            "imagens/Valtra BM125-3.jpg.jpeg",
            "imagens/Valtra BM125-4.jpg.jpeg",
            "imagens/Valtra BM125-5.jpg.jpeg",
            "imagens/Valtra BM125-6.jpg.jpeg",
            "imagens/Valtra BM125-7.jpg.jpeg",
            "imagens/Valtra BM125-8.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 30,
        "nome": "Trator Massey Ferguson 290 (Original/3 Alavancas)",
        "marca": "Massey Ferguson",
        "ano": 1994,
        "preco": 90000,
        "local": "Região de Marília-SP",
        "imagens": [
            "imagens/MF 290-01.jpg.jpg",
            "imagens/MF 290-02.jpg.jpg",
            "imagens/MF 290-03.jpg.jpg",
            "imagens/MF 290-04.jpg.jpg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 31,
        "nome": "PÁ CARREGADEIRA VOLVO LF70",
        "marca": "Volvo",
        "ano": 2013,
        "horas": 20601,
        "preco_anterior": 305000,
        "preco": 290000,
        "local": "Região de Botucatu-SP",
        "imagens": [
            "Cliente Raphael/pa_carregaderia_LF70_7.jpg.jpeg",
            "Cliente Raphael/pa_carregaderia_LF70_6.jpg.jpeg",
            "Cliente Raphael/pa_carregaderia_LF70_5.jpg.jpeg",
            "Cliente Raphael/pa_carregaderia_LF70_4.jpg.jpeg",
            "Cliente Raphael/pa_carregaderia_LF70_3.jpg.jpeg",
            "Cliente Raphael/pa_carregaderia_LF70_2.jpg.jpeg",
            "Cliente Raphael/pa_carregaderia_LF70_1.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 32,
        "nome": "Bobcat E35 (Único Dono)",
        "marca": "Bobcat",
        "ano": 2018,
        "horas": 3200,
        "preco": 185000,
        "local": "Região de Marília-SP",
        "imagens": [
            "imagens/BobcatE35-1.jpg.jpeg",
            "imagens/BobcatE35-2.jpg.jpeg",
            "imagens/BobcatE35-3.jpg.jpeg",
            "imagens/BobcatE35-4.jpg.jpeg",
            "imagens/BobcatE35-5.jpg.jpeg",
            "imagens/BobcatE35-6.jpg.jpeg",
            "imagens/BobcatE35-7.jpg.jpeg",
            "imagens/BobcatE35-8.jpg.jpeg",
            "imagens/BobcatE35-9.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 33,
        "nome": "Trator Valtra BM110",
        "marca": "Valtra",
        "ano": 2004,
        "horas": 10900,
        "preco": 110000,
        "local": "Região de Marília-SP",
        "imagens": [
            "imagens/Valtra-BM-01.jpg.jpeg",
            "imagens/Valtra-BM-02.jpg.jpeg",
            "imagens/Valtra-BM-03.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 34,
        "nome": "Trator MF 4275 - Lâmina e concha com bomba independente (Único Dono)",
        "marca": "Massey Ferguson",
        "ano": 2013,
        "horas": 3400,
        "preco": 155000,
        "local": "Região de Marília-SP",
        "imagens": [
            "imagens/MF 4275-1.jpg.jpeg",
            "imagens/MF 4275-2.jpg.jpeg",
            "imagens/MF 4275-3.jpg.jpeg"
        ],
        "tipo": "Trator",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 35,
        "nome": "Plantadeira Fankhauser 5030 9 linhas - 45cm (Micron Instalado)",
        "marca": "Fankhauser",
        "ano": 2008,
        "preco": 53000,
        "local": "Região de Espírito Santo do Turvo-SP",
        "imagens": [
            "imagens/Plantadeira Fankhauser 5030 9 linhas-06.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-07.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-08.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-09.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-10.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-01.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-02.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-03.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-04.jpg.jpeg",
            "imagens/Plantadeira Fankhauser 5030 9 linhas-05.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 36,
        "nome": "Distribuidor de Adubo e Calcário - Tatu DCA2 7500 - Esteira 80cm (Único dono)",
        "marca": "Tatu Marchesan",
        "ano": 2013,
        "preco": 30000,
        "local": "Região de Quatá-SP",
        "imagens": [
            "imagens/Distribuidor tatu 7500-2013-02.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-2013-03.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-2013-04.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-2013-05.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-2013-06.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-2013-01.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 37,
        "nome": "Afofador Duplo de Mandioca",
        "marca": "Arados Tupã",
        "ano": "2019/2020",
        "preco": 33000,
        "local": "Região de Quatá-SP",
        "imagens": [
            "imagens/Afofador-01.jpg.jpeg",
            "imagens/Afofador-02.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 38,
        "nome": "Roçadeira Dupla Tatu",
        "marca": "Tatu Marchesan",
        "ano": 2020,
        "preco": 34000,
        "local": "Região de Quatá-SP",
        "imagens": [
            "imagens/Roçadeiradupla-01.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 39,
        "nome": "Pulverizador Jacto Advance 3000 - 24 metros de barra (GPS LB1100 e Corte de Seção - Cardan Grande Angular)",
        "marca": "Jacto",
        "ano": 2017,
        "preco": 112000,
        "local": "Região de Itapeva-SP",
        "imagens": [
            "imagens/Puverizador Jacto Advance 3000-01.jpg.jpeg",
	    "imagens/Puverizador Jacto Advance 3000-02.jpg.jpeg",
	    "imagens/Puverizador Jacto Advance 3000-03.jpg.jpeg",
	    "imagens/Puverizador Jacto Advance 3000-04.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 45,
        "nome": "Pulverizador Jacto Columbia 2000 - 18 metros",
        "marca": "Jacto",
        "ano": 2000,
        "preco": 17000,
        "local": "Região de Palestina-SP",
        "imagens": [
            "imagens/Jacto Columbia 2000-01.jpg.jpeg",
            "imagens/Jacto Columbia 2000-02.jpg.jpeg",
            "imagens/Jacto Columbia 2000-03.jpg.jpeg",
            "imagens/Jacto Columbia 2000-04.jpg.jpeg",
            "imagens/Jacto Columbia 2000-05.jpg.jpeg",
            "imagens/Jacto Columbia 2000-06.jpg.jpeg",
            "imagens/Jacto Columbia 2000-07.jpg.jpeg",
            "imagens/Jacto Columbia 2000-08.jpg.jpeg",
            "imagens/Jacto Columbia 2000-09.jpg.jpeg",
            "imagens/Jacto Columbia 2000-10.jpg.jpeg",
            "imagens/Jacto Columbia 2000-11.jpg.jpeg",
            "imagens/Jacto Columbia 2000-12.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 46,
        "nome": "Pulverizador Futurjet- Modelo 1422x (com desligamento de seções - Bomba JP150 - 28mts de barra - Motor FPT - Piloto automático e Agricultura de precisão Agres)",
        "marca": "Futurjet",
        "ano": 2022,
        "preco": 165000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Pulverizador Futurjet-01.jpg.jpeg",
            "imagens/Pulverizador Futurjet-02.jpg.jpeg",
            "imagens/Pulverizador Futurjet-03.jpg.jpeg",
            "imagens/Pulverizador Futurjet-04.jpg.jpeg",
            "imagens/Pulverizador Futurjet-05.jpg.jpeg",
            "imagens/Pulverizador Futurjet-06.jpg.jpeg",
            "imagens/Pulverizador Futurjet-07.jpg.jpeg",
            "imagens/Pulverizador Futurjet-08.jpg.jpeg",
            "imagens/Pulverizador Futurjet-09.jpg.jpeg",
            "imagens/Pulverizador Futurjet-10.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 47,
        "nome": "Grade Civemasa 14x38",
        "marca": "Civemasa",
        "ano": 2022,
        "preco": 110000,
        "local": "Região de Tapurah-MT",
        "imagens": [
            "imagens/Grade civemasa 14x38-01.jpg.jpeg",
            "imagens/Grade civemasa 14x38-02.jpg.jpeg",
            "imagens/Grade civemasa 14x38-03.jpg.jpeg",
            "imagens/Grade civemasa 14x38-04.jpg.jpeg",
            "imagens/Grade civemasa 14x38-05.jpg.jpeg",
            "imagens/Grade civemasa 14x38-06.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 48,
        "nome": "Bazuka Jan 25.000 (Descarga rápida - Kit combate a incêndio)",
        "marca": "Jan",
        "ano": 2017,
        "preco": 190000,
        "local": "Região de Tapurah-MT",
        "imagens": [
            "imagens/Bazuka jan 25.000-01.jpg.jpeg",
            "imagens/Bazuka jan 25.000-02.jpg.jpeg",
            "imagens/Bazuka jan 25.000-03.jpg.jpeg",
            "imagens/Bazuka jan 25.000-04.jpg.jpeg",
            "imagens/Bazuka jan 25.000-05.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 49,
        "nome": "Tanque São José - TA 12000",
        "marca": "São José",
        "ano": 2021,
        "preco": 160000,
        "local": "Região de Tapurah-MT",
        "imagens": [
            "imagens/Tanque São José-01.jpg.jpeg",
            "imagens/Tanque São José-02.jpg.jpeg",
            "imagens/Tanque São José-03.jpg.jpeg",
            "imagens/Tanque São José-04.jpg.jpeg",
            "imagens/Tanque São José-05.jpg.jpeg",
            "imagens/Tanque São José-06.jpg.jpeg",
            "imagens/Tanque São José-07.jpg.jpeg",
            "imagens/Tanque São José-08.jpg.jpeg",
            "imagens/Tanque São José-09.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 50,
        "nome": "Plataforma de milho 8140 (18 linhas x 45cm)",
        "marca": "Stara",
        "ano": 2022,
        "preco": 125000,
        "local": "Região de Tapurah-MT",
        "imagens": [
            "imagens/Plataforma Stara Brava 8140-01.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-02.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-03.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-04.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-05.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-06.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-07.jpg.jpeg",
            "imagens/Plataforma Stara Brava 8140-08.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 51,
        "nome": "Pulverizador Uniport 2000 - 24 metros de barra (Com Piloto Trimble Ez-pilot)",
        "marca": "Jacto",
        "ano": 2001,
        "preco": 190000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Uniport 2000-01.jpg.jpeg",
            "imagens/Uniport 2000-02.jpg.jpeg",
            "imagens/Uniport 2000-03.jpg.jpeg",
            "imagens/Uniport 2000-04.jpg.jpeg",
            "imagens/Uniport 2000-05.jpg.jpeg",
            "imagens/Uniport 2000-06.jpg.jpeg",
            "imagens/Uniport 2000-07.jpg.jpeg",
            "imagens/Uniport 2000-08.jpg.jpeg",
            "imagens/Uniport 2000-09.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 52,
        "nome": "Pulverizador Uniport 3030 - 32 metros de barra (Desligamento bico a bico - Chicote de barras e quadro novos - Pilot hidráulico Trimble)",
        "marca": "Jacto",
        "ano": 2018,
        "horas": 8000,
        "preco": 620000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Uniport 3030-tangaradaserra-01.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-02.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-03.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-04.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-05.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-06.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-07.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-08.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-09.jpg.jpeg",
            "imagens/Uniport 3030-tangaradaserra-10.jpg.jpeg"

        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 53,
        "nome": "Distribuidor Jan - Lancer 12000Th (Com Taxa Variável Hexagon Ti7 - NUNCA USADO)",
        "marca": "Jan",
        "ano": 2022,
        "preco": 297000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Distribuidor Jan-01.jpg.jpeg",
            "imagens/Distribuidor Jan-02.jpg.jpeg",
            "imagens/Distribuidor Jan-03.jpg.jpeg",
            "imagens/Distribuidor Jan-04.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 54,
        "nome": "Distribuidor de Adubo e Calcário - Tatu DCA2 7500 - Esteira 80cm",
        "marca": "Tatu Marchesan",
        "ano": 2020,
        "preco": 40000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Distribuidor tatu 7500-tangara da serra-01.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-tangara da serra-02.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-tangara da serra-03.jpg.jpeg",
            "imagens/Distribuidor tatu 7500-tangara da serra-04.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    },
    {
        "id": 55,
        "nome": "Embutidor JM - Eg420s (NUNCA USADO)",
        "marca": "JM",
        "ano": 2022,
        "preco": 65000,
        "local": "Região de Tangará da Serra-MT",
        "imagens": [
            "imagens/Embutidor JM-01.jpg.jpeg",
            "imagens/Embutidor JM-02.jpg.jpeg",
            "imagens/Embutidor JM-03.jpg.jpeg",
            "imagens/Embutidor JM-04.jpg.jpeg"
        ],
        "tipo": "Implementos",
        "vendedor": {
            "telefone": "16 99785-4876",
            "email": "contato.agrogiro@gmail.com"
        }
    }
    
];
