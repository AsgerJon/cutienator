//  Written by hand on 2026-12-22, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's function that belongs to no class, of
//  QtDataVisualization.
#include <QtDataVisualization/qutils.h>

//  QSurfaceFormat qDefaultSurfaceFormat(bool antialias)
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_cute_default_surface_format(bool antialias) {
  return new QSurfaceFormat(qDefaultSurfaceFormat(antialias));
}
