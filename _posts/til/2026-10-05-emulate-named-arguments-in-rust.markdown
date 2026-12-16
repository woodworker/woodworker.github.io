---
layout: post
title: "Emulate Named Arguments in Rust"
date: 2026-10-05
categories: til
tags: [rust]
lang: de
---

Anstatt alle Parameter in einem Wust an eine Rust-Funktion zu übergeben, zusammengehörige in ein Struct packen.

Also anstatt
```rust
pub fn crop_imm<I: GenericImageView>(
    image: &I,
    x: u32,
    y: u32,
    width: u32,
    height: u32,
) -> SubImage<&I> {
    // ...
}

let cropped = image::imageops::crop_imm(&img, 10, 20, 200, 100);
```

lieber mit struct arbeiten

```rust
struct Crop {
    x: u32,
    y: u32,
    width: u32,
    height: u32,
}

fn crop_imm<I: GenericImageView>(
    image: &I,
    crop: Crop,
) -> SubImage<&I> {
    // ...
}

let cropped = image::imageops::crop_imm(
    &img,
    Crop {
        x: 10,
        y: 20,
        width: 200,
        height: 100,
    },
);
```

Hat den Vorteil, dass Parameter im Struct in beliebiger Reihenfolge sein können.
Und durch `impl Default` können dann auch noch Standardwerte gegeben werden.

Quelle: <https://corrode.dev/blog/named-arguments-at-home/>
