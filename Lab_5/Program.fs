module Lab5

// 1. Кортеж и каррирование
let sumAndProduct (a, b) = (a + b, a * b)
let sumAndProductCurried a b = (a + b, a * b)

// 2–3. Сумма целых чисел от first до last включительно
let rec sumRange first last =
    if first > last then 0
    elif first = last then first
    else first + sumRange (first + 1) last

let sumRangeTail first last =
    let rec loop current total =
        if current > last then total
        elif current = last then total + current
        else loop (current + 1) (total + current)
    loop first 0

// 4. Каждый такт переключает светофор в следующее состояние
let rec red = function
    | [] -> "красный"
    | () :: ticks -> green ticks
and green = function
    | [] -> "зелёный"
    | () :: ticks -> yellow ticks
and yellow = function
    | [] -> "жёлтый"
    | () :: ticks -> red ticks

// 5. Функция суммирования передаётся вместе с аргументами
let applyTuple (a, b, c, add: int * int * int -> int) = add (a, b, c)
let applyCurried a b c (add: int -> int -> int -> int) = add a b c

// 6. Обобщённые параметры и вывод типов по операциям
let triple a b c = (a, b, c)
let typedTriple a b c = (a + 0, b + 0.0, c + "")

// 7. Сначала задаём операцию, затем получаем функцию трёх аргументов
let makeAdder add a b c = add (add a b) c
let addInts = makeAdder (fun (x: int) y -> x + y)
let addFloats = makeAdder (fun (x: float) y -> x + y)
let addStrings = makeAdder (fun (x: string) y -> x + y)

// 8. Чётные числа и их степени
let evenPowers =
    [ for x in 1..10 do
          if x % 2 = 0 then yield (x, x * x, x * x * x) ]

// 9. Обход списка с помощью Head и Tail
let square x = x * x

let rec squaresIf (xs: int list) =
    if xs.IsEmpty then []
    else square xs.Head :: squaresIf xs.Tail

let rec squaresMatch = function
    | [] -> []
    | xs -> square xs.Head :: squaresMatch xs.Tail

// 10. Вложенные вызовы
let isEven x = x % 2 = 0

let combinations xs =
    let evens = List.sort (List.filter isEven xs)
    let squares = List.map square evens
    (List.sum squares, List.fold (+) 0 squares, List.zip evens squares)

// 11. Те же три комбинации через оператор потока
let combinationsPipe xs =
    let evens = xs |> List.filter isEven |> List.sort
    let squares = evens |> List.map square
    (squares |> List.sum, squares |> List.fold (+) 0, squares |> List.zip evens)

// 12. Те же три комбинации через композицию функций
let combinationsCompose xs =
    let evens = List.filter isEven >> List.sort
    let squares = evens >> List.map square
    let sum = squares >> List.sum
    let fold = squares >> List.fold (+) 0
    let pairs = squares >> List.zip (evens xs)
    (sum xs, fold xs, pairs xs)

let printCombinations number (sum, fold, pairs) =
    printfn "%d. sum = %d, fold = %d, zip = %A" number sum fold pairs

[<EntryPoint>]
let main _ =
    printfn "Лабораторная работа №5. Функции и обработка данных в F#"
    printfn "1. (3, 4) и 3 4: %A и %A"
        (sumAndProduct (3, 4)) (sumAndProductCurried 3 4)
    printfn "2. Сумма от 2 до 6: %d" (sumRange 2 6)
    printfn "3. Сумма с аккумулятором: %d" (sumRangeTail 2 6)
    for n in 0..3 do
        printfn "4. Тактов: %d, свет: %s" n (red (List.replicate n ()))

    let s1 = applyTuple (1, 2, 3, fun (a, b, c) -> a + b + c)
    let s2 = applyCurried 1 2 3 (fun a b c -> a + b + c)
    printfn "5. Суммирование с лямбдой: %d и %d" s1 s2
    printfn "6. Кортежи: %A и %A" (triple true "F#" 5) (typedTriple 2 1.5 "F#")
    printfn "7. Сложение: %d, %.2f, %s"
        (addInts 1 2 3) (addFloats 0.5 1.25 2.0) (addStrings "ко" "ро" "ва")
    printfn "8. Степени: %A" evenPowers
    let xs = [3; -2; 0]
    printfn "9. Квадраты %A: %A и %A" xs (squaresIf xs) (squaresMatch xs)

    let numbers = [6; 1; 4; 3; 2; 5]
    printfn "Исходный список: %A" numbers
    printCombinations 10 (combinations numbers)
    printCombinations 11 (combinationsPipe numbers)
    printCombinations 12 (combinationsCompose numbers)
    0
