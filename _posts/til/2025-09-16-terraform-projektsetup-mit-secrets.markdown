---
layout: post
title: "Terraform Projektsetup mit Secrets"
date: 2025-09-16
categories: til
tags: [terraform]
lang: de
---

In Projekten mit Terraform, die Secrets immer in einem eigenen Terraform "Projekt" deployen.
Dadurch bleiben Secrets erhalten, auch wenn man andere Teile mit `terraform destroy` entfernt.
