//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxmlQml/6.12.0/QtScxmlQml/private/eventconnection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxmlQml/private/qscxmlqmlglobals_p.h>
#include <QtScxmlQml/QtScxmlQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxmlQml/private/eventconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QScxmlEventForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventForeign22qt_qmlMarker_anonymousEv(
    QScxmlEventForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QScxmlEventForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventForeign20qt_qmlMarker_foreignEv(
    QScxmlEventForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QScxmlEventForeign::~QScxmlEventForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventForeignD1Ev(QScxmlEventForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlEventForeign::QScxmlEventForeign()
extern "C" Q_DECL_EXPORT
QScxmlEventForeign *ritual_ZN18QScxmlEventForeignC1Ev() {
  return new QScxmlEventForeign();
}

//  QScxmlEventForeign::QScxmlEventForeign(const QScxmlEventForeign &other)
extern "C" Q_DECL_EXPORT
QScxmlEventForeign *ritual_ZN18QScxmlEventForeignC1ERKS_(
    const QScxmlEventForeign *other) {
  return new QScxmlEventForeign(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlEventForeign, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlEventForeign() {
  return new QMetaType(QMetaType::fromType<QScxmlEventForeign>());
}

//  the meta-object moc wrote for QScxmlEventForeign, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlEventForeign() {
  return &QScxmlEventForeign::staticMetaObject;
}
