import pygame
import random
import math

pygame.init()

print("Made by Muhammad Darrell Alvaro Dama, Fitzgabriel Rinsen, Muhammad Akmal Abian, and Sultan ___ (all) from grade 9.11")

# Functions
if True:
    # -- uhh functions go here yea --

    def GetCoinIMG(CoinID):
        return pygame.image.load(f'coin{CoinID}.png').convert_alpha()

    def GetImage(Image):
        return pygame.image.load(f'{Image}').convert_alpha()

    def objxmid(ob):
        return ob.get_width() / 2
    def objymid(ob):
        return ob.get_height() / 2

    def RenderObj(Object, X, Y, Width, Height, Rotation):
        rotated_image = pygame.transform.rotate(pygame.transform.scale(Object, (Width, Height)), Rotation)
        new_rect = rotated_image.get_rect(center = (middle_X + X, middle_Y + Y))
        screen.blit(rotated_image, new_rect.topleft)
        return pygame.Rect(new_rect)

    def RenderShape(Shape, X, Y, Width, Height, Color):
        shape_surf = pygame.Surface((Width, Height), pygame.SRCALPHA)
        if Shape == 'rect':
            pygame.draw.rect(shape_surf, Color, (0, 0, Width, Height))
        elif Shape == 'circle':
            pygame.draw.ellipse(shape_surf, Color, (0, 0, Width, Height))
        new_rect = shape_surf.get_rect(center = (middle_X + X, middle_Y + Y))
        screen.blit(shape_surf, new_rect.topleft)
        return pygame.Rect(new_rect)

    def rendertext(Text, X, Y, Color, max_width=None, line_spacing=2):
        def wrap_line(line, font, max_w):
            if not max_w:
                return [line]
            words = line.split(' ')
            lines = []
            cur = ''
            for w in words:
                test = (cur + ' ' + w).strip()
                if font.size(test)[0] <= max_w:
                    cur = test
                else:
                    if cur:
                        lines.append(cur)
                    cur = w
            if cur:
                lines.append(cur)
            return lines

        # break input into explicit lines, then wrap each
        raw_lines = Text.split('\n')
        lines = []
        for rl in raw_lines:
            lines.extend(wrap_line(rl, font, max_width))

        # prepare rendered surfaces
        rendered = [font.render(l, True, Color) for l in lines]
        heights = [surf.get_height() for surf in rendered]
        total_h = sum(heights) + line_spacing * (len(rendered) - 1)

        start_x = middle_X + X
        start_y = middle_Y + Y - total_h / 2

        y = start_y
        for surf in rendered:
            rect = surf.get_rect(center=(start_x, y + surf.get_height() / 2))
            screen.blit(surf, rect)
            y += surf.get_height() + line_spacing

    def PosFromMid(X, Y):
        return (middle_X + X, (middle_Y + Y))

    def GetObjectPos(Object):
        return (middle_X - objxmid(Object), (middle_Y - objymid(Object)))

    def DrawHitbox(Object):
        return pygame.Rect(GetObjectPos(Object)[0], GetObjectPos(Object)[1], Object.get_width() - (0.1 * Object.get_width()), Object.get_height() - (0.1 * Object.get_height()))

    def PlaySound(Sound, Loop, Fade):
        S = pygame.mixer.Sound(f'{Sound}.mp3')
        pygame.mixer.Sound.play(S, Loop, 0, Fade)

    def DrawInGrid(Shape, X, Y, Width, Height, Color, Gx, Gy, space):

        for gy in range(Gy):
            nX = X
            nY = Y + gy * (Height + space)

            for gx in range(Gx):
                RenderShape(Shape, nX, nY, Width, Height, Color)
                nX += Width + space

    def AddCoinToInv(CoinIDR):
        CoinINV.append(CoinIDR)

    def SelectCoinFromInv(CoinIDI):
        if CoinIDI in CoinINV:
            CoinID = CoinIDI

#Variables
if True:
    # -- Variables --
    cos = math.cos
    sin = math.sin

    i = 1
    CoinINV = []
    Rolled = 0
    Coin_Size = 120
    GH = 0
    screen = pygame.display.set_mode((640,640), pygame.RESIZABLE)
    Coin_img = pygame.image.load('coin0.png').convert_alpha()
    Coin_img = pygame.transform.scale(Coin_img, (Coin_Size, Coin_Size))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, size=30)
    Heads = 0
    Tails = 0
    Clicks = 0
    CoinID = 0
    LuckMultiplier = 1
    Special = 0
    Luck = 0
    LuckTempMultiplier = 0
    Coin = ''
    Desc = ''
    Flipping = 0
    dt = 0
    Flip = 0.5
    CD = 0
    maxcoinflipheight = 125
    hitceiling = False
    mincoinflipheight = 0
    cfheight = mincoinflipheight
    Coin_shaded = Coin_img.copy()
    H = 1
    CoinBG = Coin_img.copy()
    NavLeft = True
    NavRight = True
    NavedLeft = False
    NavedRight = False
    Page = 'Home'
    Arrow_Img = GetImage('Arrow.png').copy()
    Quid = 0

    # THE MIDDLE NEVER FORGETS
    middle_X = screen.get_width() / 2
    middle_Y = screen.get_height() / 2
# -- testing (print) --

# -- game loop --

Run = True

# -- DEBUG FOR TESTING --
    # -- change the CoinID to the coin you want --
CoinID = 4

# -- REMEBER TO DELETE THIS --

while Run:

    # -- gameloop variables (idfk if they work outside ts) --
    middle_X = screen.get_width() / 2
    middle_Y = screen.get_height() / 2
    screen.fill((200, 210, 255))
    CD = round(Flipping, 2)
    mouse = pygame.mouse
    time = (pygame.time.get_ticks() / 1000)
    # -- game rendering HELL YESSSS --
    DrawInGrid('circle',((((screen.get_width()) / 2) * -2) + cos(time) * 25), ((((screen.get_height() - 100) / 2) * -2) + sin(time) * 25), 75, 75, (230, 230, 255, 100), 20 , 20, 50)
    Coin_img = GetCoinIMG(CoinID)
    Coin_img = pygame.transform.scale(Coin_img, (Coin_Size, Coin_Size))

    MoneyTXT = rendertext(f'Money: {Quid}$', ((screen.get_width() / 2) * -1) + 100, ((screen.get_height() / 2)) - 65, (0, 0, 0), max_width=400, line_spacing=5)

    if Page == 'Home':

        
        
        if Clicks == 0:
            rendertext('Click Thine Coin', 0, -160, (0, 0, 0))
        else:
            rendertext(f'clicks: {Clicks}, heads: {Heads}, tails: {Tails}, luck: {Luck}', 0, -160, (0, 0, 0))
            rendertext(f'current coin: {Coin}', 0, -130, (0, 0, 0))
            rendertext(f'cooldown: {CD}', 0, 100, (0, 0, 0))

    if Page == 'Home':
        NavRight = True
        if NavedRight == True:
            Page = 'Shop'
            NavedRight = False
            NavedLeft = False
        


        RenderObj(CoinBG, 0, 0, Coin_Size + 10 - cfheight, Coin_Size + 10 - cfheight, 0)
        CoinBG = Coin_img.copy()
        CoinBG.fill((0, 0, 0, 100), special_flags=pygame.BLEND_RGBA_MULT)
        Coin_hitbox = DrawHitbox(Coin_img)
        
        if Flipping <= 0:
            RenderObj(Coin_shaded, 0, 0, Coin_Size, Coin_Size, 0)
        else:
            RenderObj(Coin_shaded, 0, 0, ((Coin_Size + cfheight) * rotation), Coin_Size + cfheight, 0)

        if Flipping > 0:
            if cfheight < maxcoinflipheight and not hitceiling:
                cfheight += 10 / round(Flip - 1)
            elif cfheight >= maxcoinflipheight:
                cfheight -= 15 / round(Flip - 1)
                hitceiling = True
            elif hitceiling and cfheight >= mincoinflipheight + 5:
                cfheight -= 15 / round(Flip - 1)
            if cfheight > 0:
                rotation = 0.2 + 0.8 * abs(math.sin((time * random.randint(15, 20))))
                Coin_shaded = Coin_img.copy()
                Coin_shaded.fill((255 * rotation, 255 * rotation, 255 * rotation), special_flags=pygame.BLEND_RGB_MULT)
            else:
                rotation = 1
                if H == 1:
                    Coin_shaded = Coin_img.copy()
                    if GH == 1:
                        Heads += 1
                        GH = 0
                        Quid += Gain * HMult
                        PlaySound(CoinHSound, 0, 0)
                else:
                    if GT == 1:
                        Tails += 1
                        GT = 0
                        Quid += Gain * TMult
                        if CoinTSound:
                            PlaySound(CoinTSound, 0, 0)
                    Coin_shaded = Coin_img.copy()
                    Coin_shaded.fill((180, 180, 180), special_flags=pygame.BLEND_RGB_MULT)
        else:
            cfheight = mincoinflipheight
            hitceiling = False
            rotation = 0
            if H == 1:
                Coin_shaded = Coin_img.copy()
            else:
                Coin_shaded = Coin_img.copy()
                Coin_shaded.fill((180, 180, 180), special_flags=pygame.BLEND_RGB_MULT)


        CoinBG = Coin_img.copy()
        CoinBG.fill((0, 0, 0, 100), special_flags=pygame.BLEND_RGBA_MULT)
        Coin_hitbox = DrawHitbox(Coin_img)
        
        if Flipping <= 0:
            RenderObj(Coin_shaded, 0, 0, Coin_Size, Coin_Size, 0)
        else:
            RenderObj(Coin_shaded, 0, 0, (Coin_Size + cfheight) * rotation, Coin_Size + cfheight, 0)

        if Flipping > 0:
            if cfheight < maxcoinflipheight and not hitceiling:
                cfheight += 15 / round(Flip - 1)
            elif cfheight >= maxcoinflipheight:
                cfheight -= 15 / round(Flip - 1)
                hitceiling = True
            elif hitceiling and cfheight >= mincoinflipheight + 5:
                cfheight -= 15 / round(Flip - 1)
            if cfheight > 0:
                rotation = 0.2 + 0.8 * abs(math.sin((time * random.randint(15, 25))))
                Coin_shaded = Coin_img.copy()
                Coin_shaded.fill((255 * rotation, 255 * rotation, 255 * rotation), special_flags=pygame.BLEND_RGB_MULT)
            else:
                rotation = 1
                if H == 1:
                    Coin_shaded = Coin_img.copy()
                    if GH == 1:
                        Heads += 1
                        GH = 0
                        Quid += Gain * HMult
                        PlaySound(CoinHSound, 0, 0)
                else:
                    if GT == 1:
                        Tails += 1
                        GT = 0
                        Quid += Gain * TMult
                        if CoinTSound:
                            PlaySound(CoinTSound, 0, 0)
                    Coin_shaded = Coin_img.copy()
                    Coin_shaded.fill((180, 180, 180), special_flags=pygame.BLEND_RGB_MULT)
        else:
            cfheight = mincoinflipheight
            hitceiling = False
            rotation = 0
            if H == 1:
                Coin_shaded = Coin_img.copy()
            else:
                Coin_shaded = Coin_img.copy()
                Coin_shaded.fill((180, 180, 180), special_flags=pygame.BLEND_RGB_MULT)

    if Page == 'Shop':
        NavRight = False
        if NavedLeft == True:
            Page = 'Home'
            NavedLeft = False
            NavedRight = False
        Shopcoin = GetImage('ShopCoin.png')
        ShopR1 = GetImage('ShopR1.png')
        ShopR10 = GetImage('ShopR10.png')
        RenderObj(Shopcoin, 0, -75, Coin_Size, Coin_Size, 0)
        R1 = RenderObj(ShopR1, 0, (screen.get_height() / 5) + 20, 235, 55, 0)
        rendertext('100', 235 / 2 + 30, (screen.get_height() / 5) + 20, (0, 0, 0))
        R10 = RenderObj(ShopR10, 0, (screen.get_height() / 5) + 95, 235, 55 , 0)
        

    if NavRight == True:
        Rightar = RenderObj(Arrow_Img, screen.get_width() / 2 - 30, 0, 50, 50, 180)
    if NavLeft == True:
        Leftar = RenderObj(Arrow_Img, ((screen.get_width() / 2) * -1) + 30, 0, 50, 50, 0)



    pygame.display.set_caption('Coinlucky')
    pygame.display.set_icon(Coin_img)

    # -- Coins --

    CoinRarity = [1, 6, 10, 17, 20]

    if CoinID == 0:
        Coin = 'Starter Coin'
        Desc = 'God summoning 11929 project moon sleeper agents to say "Project moon mentioned"'
        Flip = 3
        LuckMultiplier = 1
        Special = 1
        HMult = 1
        TMult = 0.5
        Gain = 2
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud'
    elif CoinID == 1:
        Coin = 'Common Coin'
        Desc = 'Its *maybe* a tiny bit more lucky than the starter coin'
        Flip = 3
        LuckMultiplier = 1.25
        Special = 0
        HMult = 1
        TMult = 0.5
        Gain = 5
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud'
    elif CoinID == 2:
        Coin = 'Uncommon Coin'
        Desc = 'Glorified Common Coin, Every RNG needs an uncommon something'
        Flip = 2.7
        LuckMultiplier = 1.42
        Special = 0
        HMult = 1.2
        TMult = 0.5
        Gain = 5
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud' 
    elif CoinID == 3:
        Coin = 'Rare Coin'
        Desc = 'You feel a slight tingle in your pocket... is it luck? Probably not'
        Flip = 3
        LuckMultiplier = 1.55
        Special = 0
        HMult = 1.5
        TMult = 0.2
        Gain = random.randint(5, 10)
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud'
    elif CoinID == 4:
        Coin = 'Unbreakable Coin'
        Desc = 'Red Limbus Coin, satisfactory'
        Flip = 3.5
        LuckMultiplier = 1.7
        Special = 1
        HMult = 1.7
        TMult = 0.4
        Gain = random.randint(10, 20)
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud'
    elif CoinID == 5:
        Coin = 'Poker Chip'
        Desc = '"Lets go gambling!"'
        Flip = 3
        LuckMultiplier = 1
        Special = 0
        HMult = 2
        TMult = 0.2
        Gain = random.randint(25, 50)
        CoinHSound = 'Icantstopwinning'
        CoinTSound = 'Awwdangit'
    elif CoinID == 'admin':
        Coin = 'Admin Coin'
        Desc = 'Testing purposes'
        Flip = 0.3
        LuckMultiplier = 67
        Special = 1
        HMult = 100
        TMult = 100
        Gain = random.randint(10, 20)
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud.mp3'

    elif CoinID == '':
        Coin = ''
        Desc = ''
        Flip = 0
        LuckMultiplier = 0
        Special = 0
        HMult = 0
        TMult = 0
        Gain = 0 #random.randint(10, 20)
        CoinHSound = 'LCoinH'
        CoinTSound = 'thud.mp3'

    # -- window --

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Run = False

        if NavLeft == True:
            if Leftar.collidepoint(mouse.get_pos()):
                if event.type == pygame.MOUSEBUTTONDOWN:
                    print('left arrow Clicked')
                    NavedLeft = True

        if NavRight == True:
            if Rightar.collidepoint(mouse.get_pos()):
                if event.type == pygame.MOUSEBUTTONDOWN:
                    print('right arrow Clicked')
                    NavedRight = True

    # -- shop --

        if Page == 'Shop':
            if Rolled <= 0:
                if R1.collidepoint(mouse.get_pos()):
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if Quid >= -100:
                            Quid -= -100
                            Rolled = 1
                            print('clickr1')
                elif R10.collidepoint(mouse.get_pos()):
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if Quid >= -1000:
                            Quid -= -1000
                            Rolled = 10
                
                i = 1

            elif Rolled > 0:
                CoinRolled = random.randint(1, max(CoinRarity)+2)
                if CoinRolled >= CoinRarity[i]:
                    if i < len(CoinRarity):
                        i += 1
                    else:
                        print(i)
                        Rolled -= 1
                        AddCoinToInv(i)
                        i = 1
                else:
                    print(i)
                    Rolled -= 1
                    AddCoinToInv(i)
                    i = 1


        



    # -- coin flipping --
        if Page == 'Home':
            if Flipping <= 0:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Coin_hitbox.collidepoint(mouse.get_pos()):
                        Flipping = Flip / 2
                        Clicks += 1
                        if LuckTempMultiplier >= 1:
                            LuckTempMultiplier -= 1
                        Raw = random.randint(1, 100)
                        Luck = Raw + ((LuckMultiplier + (LuckTempMultiplier * 2)) * (LuckMultiplier / 10))
                        if Luck > 55 - (LuckMultiplier / 2):
                            if Special >= 1 and Raw >= 99:
                                print(f'Activated {Coin}')
                                LuckTempMultiplier += 8
                                Quid += 100 * (HMult / 2)
                            GH = 1
                            H = 1
                        else:
                            GT = 1
                            H = 0.9
                        print(Clicks, Heads, Tails, Luck, LuckMultiplier + LuckTempMultiplier, Coin, Special, Raw)
            
    Quid = round(Quid, 2)
    pygame.display.flip()
    dt = clock.tick(60) / 1000
    if Flipping >= 0.0001:
        Flipping -= dt
    else:
        Flipping = 0
    


pygame.quit()