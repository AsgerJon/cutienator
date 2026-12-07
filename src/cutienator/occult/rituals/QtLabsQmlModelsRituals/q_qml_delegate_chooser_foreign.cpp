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

//  void QQmlDelegateChooserForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlDelegateChooserForeign20qt_qmlMarker_foreignEv(
    QQmlDelegateChooserForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlDelegateChooserForeign::~QQmlDelegateChooserForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlDelegateChooserForeignD1Ev(
    QQmlDelegateChooserForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  QQmlDelegateChooserForeign::QQmlDelegateChooserForeign()
extern "C" Q_DECL_EXPORT
QQmlDelegateChooserForeign *ritual_ZN26QQmlDelegateChooserForeignC1Ev() {
  return new QQmlDelegateChooserForeign();
}

//  QQmlDelegateChooserForeign::QQmlDelegateChooserForeign(const
//      QQmlDelegateChooserForeign &other)
extern "C" Q_DECL_EXPORT
QQmlDelegateChooserForeign *ritual_ZN26QQmlDelegateChooserForeignC1ERKS_(
    const QQmlDelegateChooserForeign *other) {
  return new QQmlDelegateChooserForeign(*other);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlDelegateChooserForeign, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateChooserForeign() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateChooserForeign>());
}

//  the meta-object moc wrote for QQmlDelegateChooserForeign, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlDelegateChooserForeign() {
  return &QQmlDelegateChooserForeign::staticMetaObject;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
