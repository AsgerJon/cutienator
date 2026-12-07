//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmldelegatechooser_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/qtlabsqmlmodelsexports.h>
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/QtLabsQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsQmlModels/private/qqmldelegatechooser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlDelegateChoiceForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlDelegateChoiceForeign20qt_qmlMarker_foreignEv(
    QQmlDelegateChoiceForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlDelegateChoiceForeign::~QQmlDelegateChoiceForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlDelegateChoiceForeignD1Ev(
    QQmlDelegateChoiceForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  QQmlDelegateChoiceForeign::QQmlDelegateChoiceForeign()
extern "C" Q_DECL_EXPORT
QQmlDelegateChoiceForeign *ritual_ZN25QQmlDelegateChoiceForeignC1Ev() {
  return new QQmlDelegateChoiceForeign();
}

//  QQmlDelegateChoiceForeign::QQmlDelegateChoiceForeign(const
//      QQmlDelegateChoiceForeign &other)
extern "C" Q_DECL_EXPORT
QQmlDelegateChoiceForeign *ritual_ZN25QQmlDelegateChoiceForeignC1ERKS_(
    const QQmlDelegateChoiceForeign *other) {
  return new QQmlDelegateChoiceForeign(*other);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlDelegateChoiceForeign, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateChoiceForeign() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateChoiceForeign>());
}

//  the meta-object moc wrote for QQmlDelegateChoiceForeign, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlDelegateChoiceForeign() {
  return &QQmlDelegateChoiceForeign::staticMetaObject;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
