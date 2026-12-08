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

//  bool operator==(const Tab &l, const Tab &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN21QStyleKitStylePrivate13SubElementKey3TabES3_(
    const QStyleKitStylePrivate::SubElementKey::Tab *l,
    const QStyleKitStylePrivate::SubElementKey::Tab *r) {
  return operator==(*l, *r);
}

//  QStyleKitStylePrivate::SubElementKey::Tab::Tab()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::SubElementKey::Tab *ritual_ZN21QStyleKitStylePrivate13SubElementKey3TabC1Ev() {
  return new QStyleKitStylePrivate::SubElementKey::Tab();
}

//  reads the data member int
//      QStyleKitStylePrivate::SubElementKey::Tab::index
extern "C" Q_DECL_EXPORT
int ritual_get_21QStyleKitStylePrivate13SubElementKey3Tab5index(
    QStyleKitStylePrivate::SubElementKey::Tab *self) {
  return self->index;
}

//  writes the data member int
//      QStyleKitStylePrivate::SubElementKey::Tab::index
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate13SubElementKey3Tab5index(
    QStyleKitStylePrivate::SubElementKey::Tab *self,
    int value) {
  self->index = value;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::SubElementKey::Tab::~Tab()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate13SubElementKey3TabD1Ev(
    QStyleKitStylePrivate::SubElementKey::Tab *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::SubElementKey::Tab, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_SubElementKey_Tab() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::SubElementKey::Tab>());
}

#endif  // 1
