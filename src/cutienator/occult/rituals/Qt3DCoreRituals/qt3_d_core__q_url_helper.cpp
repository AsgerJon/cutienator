//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qurlhelper_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qurlhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>

//  QString Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(const QUrl &url)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore10QUrlHelper19urlToLocalFileOrQrcERK4QUrl(
    const QUrl *url) {
  return new QString(Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(*url));
}

//  Qt3DCore::QUrlHelper::~QUrlHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QUrlHelperD1Ev(Qt3DCore::QUrlHelper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::QUrlHelper::QUrlHelper()
extern "C" Q_DECL_EXPORT
Qt3DCore::QUrlHelper *ritual_ZN8Qt3DCore10QUrlHelperC1Ev() {
  return new Qt3DCore::QUrlHelper();
}

//  Qt3DCore::QUrlHelper::QUrlHelper(const Qt3DCore::QUrlHelper &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QUrlHelper *ritual_ZN8Qt3DCore10QUrlHelperC1ERKS0_(
    const Qt3DCore::QUrlHelper *other) {
  return new Qt3DCore::QUrlHelper(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QUrlHelper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QUrlHelper() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QUrlHelper>());
}
