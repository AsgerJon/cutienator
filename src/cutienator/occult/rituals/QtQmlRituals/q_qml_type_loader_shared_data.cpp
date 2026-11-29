//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: QQmlRefPointer needs the complete
//  'QQmlScriptBlob', 'QQmlTypeData' and 'QQmlQmldirData', so their headers
//  are included. The compiler refused the file for the incomplete type. Kept
//  as it is when the generator runs again.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/6.12.0/QtQml/private/qqmlscriptblob_p.h>
#include <QtQml/6.12.0/QtQml/private/qqmltypedata_p.h>
#include <QtQml/6.12.0/QtQml/private/qqmldirdata_p.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypeLoaderSharedData::QQmlTypeLoaderSharedData()
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderSharedData *ritual_ZN24QQmlTypeLoaderSharedDataC1Ev() {
  return new QQmlTypeLoaderSharedData();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      QQmlTypeLoaderSharedData::typeCacheTrimThreshold
extern "C" Q_DECL_EXPORT
int ritual_get_24QQmlTypeLoaderSharedData22typeCacheTrimThreshold(
    QQmlTypeLoaderSharedData *self) {
  return self->typeCacheTrimThreshold;
}

//  writes the data member int
//      QQmlTypeLoaderSharedData::typeCacheTrimThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlTypeLoaderSharedData22typeCacheTrimThreshold(
    QQmlTypeLoaderSharedData *self,
    int value) {
  self->typeCacheTrimThreshold = value;
}
