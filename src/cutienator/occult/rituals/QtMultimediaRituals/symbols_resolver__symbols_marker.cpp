//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qsymbolsresolveutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qsymbolsresolveutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  SymbolsResolver::SymbolsMarker::SymbolsMarker()
extern "C" Q_DECL_EXPORT
SymbolsResolver::SymbolsMarker *ritual_ZN15SymbolsResolver13SymbolsMarkerC1Ev() {
  return new SymbolsResolver::SymbolsMarker();
}

#endif  // (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)

//  SymbolsResolver::SymbolsMarker::~SymbolsMarker()
extern "C" Q_DECL_EXPORT
void ritual_ZN15SymbolsResolver13SymbolsMarkerD1Ev(
    SymbolsResolver::SymbolsMarker *self) {
  delete self;
}

#endif  // (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)
