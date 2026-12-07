//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextlayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextlayout.h>
#include <QtCore/qrect.h>
#include <QtGui/qtextformat.h>

//  QTextInlineObject::QTextInlineObject(int i, QTextEngine *e)
extern "C" Q_DECL_EXPORT
QTextInlineObject *ritual_ZN17QTextInlineObjectC1EiP11QTextEngine(
    int i,
    QTextEngine *e) {
  return new QTextInlineObject(i, e);
}

//  QTextInlineObject::QTextInlineObject()
extern "C" Q_DECL_EXPORT
QTextInlineObject *ritual_ZN17QTextInlineObjectC1Ev() {
  return new QTextInlineObject();
}

//  bool QTextInlineObject::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QTextInlineObject7isValidEv(const QTextInlineObject *self) {
  return self->isValid();
}

//  QRectF QTextInlineObject::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QTextInlineObject4rectEv(const QTextInlineObject *self) {
  return new QRectF(self->rect());
}

//  qreal QTextInlineObject::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QTextInlineObject5widthEv(const QTextInlineObject *self) {
  return self->width();
}

//  qreal QTextInlineObject::ascent() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QTextInlineObject6ascentEv(const QTextInlineObject *self) {
  return self->ascent();
}

//  qreal QTextInlineObject::descent() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QTextInlineObject7descentEv(
    const QTextInlineObject *self) {
  return self->descent();
}

//  qreal QTextInlineObject::height() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QTextInlineObject6heightEv(const QTextInlineObject *self) {
  return self->height();
}

//  Qt::LayoutDirection QTextInlineObject::textDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK17QTextInlineObject13textDirectionEv(
    const QTextInlineObject *self) {
  return self->textDirection();
}

//  void QTextInlineObject::setWidth(qreal w)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextInlineObject8setWidthEd(
    QTextInlineObject *self,
    qreal w) {
  self->setWidth(w);
}

//  void QTextInlineObject::setAscent(qreal a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextInlineObject9setAscentEd(
    QTextInlineObject *self,
    qreal a) {
  self->setAscent(a);
}

//  void QTextInlineObject::setDescent(qreal d)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextInlineObject10setDescentEd(
    QTextInlineObject *self,
    qreal d) {
  self->setDescent(d);
}

//  int QTextInlineObject::textPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QTextInlineObject12textPositionEv(
    const QTextInlineObject *self) {
  return self->textPosition();
}

//  int QTextInlineObject::formatIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QTextInlineObject11formatIndexEv(
    const QTextInlineObject *self) {
  return self->formatIndex();
}

//  QTextFormat QTextInlineObject::format() const
extern "C" Q_DECL_EXPORT
QTextFormat *ritual_ZNK17QTextInlineObject6formatEv(
    const QTextInlineObject *self) {
  return new QTextFormat(self->format());
}

//  QTextInlineObject::~QTextInlineObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextInlineObjectD1Ev(QTextInlineObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextInlineObject::QTextInlineObject(const QTextInlineObject &other)
extern "C" Q_DECL_EXPORT
QTextInlineObject *ritual_ZN17QTextInlineObjectC1ERKS_(
    const QTextInlineObject *other) {
  return new QTextInlineObject(*other);
}

//  reads the data member int QTextInlineObject::itm
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextInlineObject3itm(QTextInlineObject *self) {
  return self->itm;
}

//  writes the data member int QTextInlineObject::itm
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextInlineObject3itm(QTextInlineObject *self, int value) {
  self->itm = value;
}

//  reads the data member QTextEngine * QTextInlineObject::eng
extern "C" Q_DECL_EXPORT
QTextEngine *ritual_get_17QTextInlineObject3eng(QTextInlineObject *self) {
  return self->eng;
}

//  writes the data member QTextEngine * QTextInlineObject::eng
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextInlineObject3eng(
    QTextInlineObject *self,
    QTextEngine *value) {
  self->eng = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextInlineObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextInlineObject() {
  return new QMetaType(QMetaType::fromType<QTextInlineObject>());
}
