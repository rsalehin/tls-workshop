# Excerpt supplied to the agent

This excerpt is written for the evaluation task. It restates, in the
repository's notation, the definitions needed for the rotation measure spread
function (RMSF). It is not a copy of any publication.

> The response of RM synthesis to a source with unit polarised intensity in
> every channel is the rotation measure spread function
>
>     R(phi) = K * sum_j w_j * exp(-2i * phi * (lambda_j^2 - lambda_0^2))     (1)
>
> where the sum runs over the observed channels j, w_j >= 0 is the weight of
> channel j, and
>
>     K = 1 / sum_j w_j                                                       (2)
>
>     lambda_0^2 = K * sum_j w_j * lambda_j^2                                 (3)
>
> Here phi is the Faraday depth in rad m^-2 and lambda_j^2 the wavelength
> squared of channel j in m^2. When no weights are specified, w_j = 1 for
> every channel.
