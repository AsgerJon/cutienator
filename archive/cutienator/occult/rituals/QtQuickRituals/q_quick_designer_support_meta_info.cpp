//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdesignersupportmetainfo_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignersupportmetainfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  bool QQuickDesignerSupportMetaInfo::isSubclassOf(QObject *object, const
//      QByteArray &superTypeName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QQuickDesignerSupportMetaInfo12isSubclassOfEP7QObjectRK10QByteArray(
    QObject *object,
    const QByteArray *superTypeName) {
  return QQuickDesignerSupportMetaInfo::isSubclassOf(object, *superTypeName);
}

//  void
//      QQuickDesignerSupportMetaInfo::registerNotifyPropertyChangeCallBack(v
//      oid (*)(QObject *, const QQuickDesignerSupport::PropertyName &)
//      callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickDesignerSupportMetaInfo36registerNotifyPropertyChangeCallBackEPFvP7QObjectRK10QByteArrayE(
    void *callback) {
  QQuickDesignerSupportMetaInfo::registerNotifyPropertyChangeCallBack(
      reinterpret_cast<void (*)(QObject *, const QQuickDesignerSupport::PropertyName &)>(callback));
}

//  void QQuickDesignerSupportMetaInfo::registerMockupObject(const char *uri,
//      int versionMajor, int versionMinor, const char *qmlName)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickDesignerSupportMetaInfo20registerMockupObjectEPKciiS1_(
    const char *uri,
    int versionMajor,
    int versionMinor,
    const char *qmlName) {
  QQuickDesignerSupportMetaInfo::registerMockupObject(
      uri,
      versionMajor,
      versionMinor,
      qmlName);
}

//  QQuickDesignerSupportMetaInfo::~QQuickDesignerSupportMetaInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickDesignerSupportMetaInfoD1Ev(
    QQuickDesignerSupportMetaInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_designer)

//  QQuickDesignerSupportMetaInfo::QQuickDesignerSupportMetaInfo()
extern "C" Q_DECL_EXPORT
QQuickDesignerSupportMetaInfo *ritual_ZN29QQuickDesignerSupportMetaInfoC1Ev() {
  return new QQuickDesignerSupportMetaInfo();
}

//  QQuickDesignerSupportMetaInfo::QQuickDesignerSupportMetaInfo(const
//      QQuickDesignerSupportMetaInfo &other)
extern "C" Q_DECL_EXPORT
QQuickDesignerSupportMetaInfo *ritual_ZN29QQuickDesignerSupportMetaInfoC1ERKS_(
    const QQuickDesignerSupportMetaInfo *other) {
  return new QQuickDesignerSupportMetaInfo(*other);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  the QMetaType of QQuickDesignerSupportMetaInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDesignerSupportMetaInfo() {
  return new QMetaType(QMetaType::fromType<QQuickDesignerSupportMetaInfo>());
}

#endif  // QT_CONFIG(quick_designer)
