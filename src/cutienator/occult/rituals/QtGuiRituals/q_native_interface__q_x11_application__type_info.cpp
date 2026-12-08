//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qguiapplication_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(xcb) || defined(Q_QDOC)
#include <QtGui/qguiapplication.h>
#include <QtCore/qmetatype.h>

//  QNativeInterface::QX11Application::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QX11Application::TypeInfo *ritual_ZN16QNativeInterface15QX11Application8TypeInfoC1Ev() {
  return new QNativeInterface::QX11Application::TypeInfo();
}

//  QNativeInterface::QX11Application::TypeInfo::TypeInfo(const
//      QNativeInterface::QX11Application::TypeInfo &other)
extern "C" Q_DECL_EXPORT
QNativeInterface::QX11Application::TypeInfo *ritual_ZN16QNativeInterface15QX11Application8TypeInfoC1ERKS1_(
    const QNativeInterface::QX11Application::TypeInfo *other) {
  return new QNativeInterface::QX11Application::TypeInfo(*other);
}

//  QNativeInterface::QX11Application::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface15QX11Application8TypeInfoD1Ev(
    QNativeInterface::QX11Application::TypeInfo *self) {
  delete self;
}

//  the QMetaType of QNativeInterface::QX11Application::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QX11Application_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QX11Application::TypeInfo>());
}

#endif  // QT_CONFIG(xcb) || defined(Q_QDOC)
