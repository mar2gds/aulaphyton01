escolha = int(input('escolha um dos computadores \n 1. computador gamer \n 2. computador de escritório \n 3. computador de escola \n 4. computador desktop \n escolhe entre 1 a 4: '))

match escolha:
    case 1:
     print('computador gamer com placa de vídeo dedicada (NVIDIA RTX ou AMD Radeon), processador potente (Intel Core i5/i7 ou Ryzen 5/7), no mínimo 16GB de RAM, armazenamento SSD rápido e uma fonte de alimentação confiável com selo 80 Plus. Um bom monitor (144Hz+) e gabinete ventilado são essenciais')
    case 2:
     print('computador de escritório com processador moderno (Intel Core i3/i5 ou Ryzen 3/5), pelo menos 8GB a 16GB de RAM, um SSD rápido (mínimo 240GB/480GB) para o sistema operacional, e uma placa-mãe compatível com fonte de alimentação confiável. Monitor, teclado, mouse e um gabinete com boa ventilação')
    case 3:
     print('computador de escola processador eficiente (Intel Core i3/i5 ou Ryzen 3/5), pelo menos 4GB a 8GB de RAM, armazenamento SSD (mínimo 120GB-256GB) para agilidade, além de boa webcam/microfone para aulas online')
    case 4:
     print('computador desktop processador (CPU), placa-mãe, memória RAM, armazenamento rápido (SSD), fonte de alimentação, gabinete e, opcionalmente, uma placa de vídeo dedicada (GPU). Periféricos como monitor, teclado e mouse são obrigatórios para operação')
    