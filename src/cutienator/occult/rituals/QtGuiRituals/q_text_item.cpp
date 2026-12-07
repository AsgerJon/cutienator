//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpaintengine.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qpaintengine.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>

//  qreal QTextItem::descent() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QTextItem7descentEv(const QTextItem *self) {
  return self->descent();
}

//  qreal QTextItem::ascent() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QTextItem6ascentEv(const QTextItem *self) {
  return self->ascent();
}

//  qreal QTextItem::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QTextItem5widthEv(const QTextItem *self) {
  return self->width();
}

//  RenderFlags QTextItem::renderFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTextItem11renderFlagsEv(const QTextItem *self) {
  return static_cast<int>(self->renderFlags().toInt());
}

//  QString QTextItem::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QTextItem4textEv(const QTextItem *self) {
  return new QString(self->text());
}

//  QFont QTextItem::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK9QTextItem4fontEv(const QTextItem *self) {
  return new QFont(self->font());
}

//  QTextItem::~QTextItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTextItemD1Ev(QTextItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextItem::QTextItem()
extern "C" Q_DECL_EXPORT
QTextItem *ritual_ZN9QTextItemC1Ev() {
  return new QTextItem();
}

//  QTextItem::QTextItem(const QTextItem &other)
extern "C" Q_DECL_EXPORT
QTextItem *ritual_ZN9QTextItemC1ERKS_(const QTextItem *other) {
  return new QTextItem(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextItem() {
  return new QMetaType(QMetaType::fromType<QTextItem>());
}
