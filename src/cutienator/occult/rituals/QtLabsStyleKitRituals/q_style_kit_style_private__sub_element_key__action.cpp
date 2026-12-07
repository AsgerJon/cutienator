//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qstylekitstyle_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLabsStyleKit/qtlabsstylekitexports.h>
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#if 1
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qstylekitstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(const Action &l, const Action &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKey6ActionES3_(
    const QStyleKitStylePrivate::SubElementKey::Action *l,
    const QStyleKitStylePrivate::SubElementKey::Action *r) {
  return operator==(*l, *r);
}

//  QStyleKitStylePrivate::SubElementKey::Action::Action()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::SubElementKey::Action *ritual_ZN21QStyleKitStylePrivate13SubElementKey6ActionC1Ev() {
  return new QStyleKitStylePrivate::SubElementKey::Action();
}

//  reads the data member const QAction *
//      QStyleKitStylePrivate::SubElementKey::Action::action
extern "C" Q_DECL_EXPORT
const QAction *ritual_get_21QStyleKitStylePrivate13SubElementKey6Action6action(
    QStyleKitStylePrivate::SubElementKey::Action *self) {
  return self->action;
}

//  writes the data member const QAction *
//      QStyleKitStylePrivate::SubElementKey::Action::action
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey6Action6action(
    QStyleKitStylePrivate::SubElementKey::Action *self,
    const QAction *value) {
  self->action = value;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::SubElementKey::Action::~Action()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate13SubElementKey6ActionD1Ev(
    QStyleKitStylePrivate::SubElementKey::Action *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::SubElementKey::Action, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_SubElementKey_Action() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::SubElementKey::Action>());
}

#endif  // 1
