---
layout: post
title: "Cloudfoundry Environment Variables"
date: 2025-08-07
categories: til
tags: [cloudfoundry, cloud]
---

Cloudfoundry has special environment variables that can not be overwritten via `cf set-env`,
even though it will gladly accept the setting of these variables and will show them when asked
via `cf env`, but they will not end up in the container.

One of them is the variable `DATABASE_URL`, as soon as a database service is bound to an app
it will set the URL from the service and ignore what's set in the environment and will only show
up when checked with `cf ssh <appname> -c 'env'`

Source: <https://docs.cloudfoundry.org/devguide/deploy-apps/environment-variable.html#DATABASE-URL>
