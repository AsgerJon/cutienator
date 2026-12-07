//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qsymbolsresolveutils_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qsymbolsresolveutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool SymbolsResolver::isLazyLoadEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15SymbolsResolver17isLazyLoadEnabledEv() {
  return SymbolsResolver::isLazyLoadEnabled();
}

//  bool SymbolsResolver::isLoaded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15SymbolsResolver8isLoadedEv(const SymbolsResolver *self) {
  return self->isLoaded();
}

//  SymbolsResolver::~SymbolsResolver()
extern "C" Q_DECL_EXPORT
void ritual_ZN15SymbolsResolverD1Ev(SymbolsResolver *self) {
  delete self;
}

//  SymbolsResolver::SymbolsResolver(const char *libLoggingName,
//      LibraryLoader loader)
extern "C" Q_DECL_EXPORT
SymbolsResolver *ritual_ZN15SymbolsResolverC1EPKcPFSt10unique_ptrI8QLibrarySt14default_deleteIS3_EEvE(
    const char *libLoggingName,
    void *loader) {
  return new SymbolsResolver(
      libLoggingName,
      reinterpret_cast<SymbolsResolver::LibraryLoader>(loader));
}

//  SymbolsResolver::SymbolsResolver(const char *libName, const char
//      *version, const char *libLoggingName)
extern "C" Q_DECL_EXPORT
SymbolsResolver *ritual_ZN15SymbolsResolverC1EPKcS1_S1_(
    const char *libName,
    const char *version,
    const char *libLoggingName) {
  return new SymbolsResolver(libName, version, libLoggingName);
}

//  QFunctionPointer SymbolsResolver::initOptionalFunction(const char *name)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15SymbolsResolver20initOptionalFunctionEPKc(
    SymbolsResolver *self,
    const char *name) {
  return reinterpret_cast<void *>(self->initOptionalFunction(name));
}

//  QFunctionPointer SymbolsResolver::initFunction(const char *name)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15SymbolsResolver12initFunctionEPKc(
    SymbolsResolver *self,
    const char *name) {
  return reinterpret_cast<void *>(self->initFunction(name));
}

//  void SymbolsResolver::checkLibrariesLoaded(SymbolsMarker *begin,
//      SymbolsMarker *end)
extern "C" Q_DECL_EXPORT
void ritual_ZN15SymbolsResolver20checkLibrariesLoadedEPNS_13SymbolsMarkerES1_(
    SymbolsResolver *self,
    SymbolsResolver::SymbolsMarker *begin,
    SymbolsResolver::SymbolsMarker *end) {
  self->checkLibrariesLoaded(begin, end);
}

#endif  // (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)

//  reads the data member const char * SymbolsResolver::m_libLoggingName
extern "C" Q_DECL_EXPORT
const char *ritual_get_15SymbolsResolver16m_libLoggingName(
    SymbolsResolver *self) {
  return self->m_libLoggingName;
}

//  writes the data member const char * SymbolsResolver::m_libLoggingName
extern "C" Q_DECL_EXPORT
void ritual_set_15SymbolsResolver16m_libLoggingName(
    SymbolsResolver *self,
    const char *value) {
  self->m_libLoggingName = value;
}

#endif  // (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)

//  the QMetaType of SymbolsResolver, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SymbolsResolver() {
  return new QMetaType(QMetaType::fromType<SymbolsResolver>());
}

#endif  // (defined(Q_OS_LINUX) || defined(Q_OS_ANDROID)) && QT_CONFIG(library)
