log_norm <- function(m) {
  lib <- Matrix::colSums(m)
  stopifnot(all(is.finite(lib) & lib > 0))

  z <- as(
    m %*% Matrix::Diagonal(x=10000/lib),
    "dgCMatrix"
  )

  dimnames(z) <- dimnames(m)
  z@x <- log1p(z@x)
  z
}
