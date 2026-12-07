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

//  bool QStyleKitStylePrivate::SubElementKey::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QStyleKitStylePrivate13SubElementKey7isValidEv(
    const QStyleKitStylePrivate::SubElementKey *self) {
  return self->isValid();
}

//  bool operator==(const SubElementKey &l, const SubElementKey &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKeyES2_(
    const QStyleKitStylePrivate::SubElementKey *l,
    const QStyleKitStylePrivate::SubElementKey *r) {
  return operator==(*l, *r);
}

//  QStyleKitStylePrivate::SubElementKey::SubElementKey()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::SubElementKey *ritual_ZN21QStyleKitStylePrivate13SubElementKeyC1Ev() {
  return new QStyleKitStylePrivate::SubElementKey();
}

//  reads the data member const QWidget *
//      QStyleKitStylePrivate::SubElementKey::widget
extern "C" Q_DECL_EXPORT
const QWidget *ritual_get_21QStyleKitStylePrivate13SubElementKey6widget(
    QStyleKitStylePrivate::SubElementKey *self) {
  return self->widget;
}

//  writes the data member const QWidget *
//      QStyleKitStylePrivate::SubElementKey::widget
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey6widget(
    QStyleKitStylePrivate::SubElementKey *self,
    const QWidget *value) {
  self->widget = value;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::SubElementKey::~SubElementKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate13SubElementKeyD1Ev(
    QStyleKitStylePrivate::SubElementKey *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::SubElementKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_SubElementKey() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::SubElementKey>());
}

#endif  // 1
