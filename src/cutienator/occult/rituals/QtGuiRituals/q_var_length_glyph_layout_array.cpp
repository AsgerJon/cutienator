//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVarLengthGlyphLayoutArray::QVarLengthGlyphLayoutArray(int totalGlyphs)
extern "C" Q_DECL_EXPORT
QVarLengthGlyphLayoutArray *ritual_ZN26QVarLengthGlyphLayoutArrayC1Ei(
    int totalGlyphs) {
  return new QVarLengthGlyphLayoutArray(totalGlyphs);
}

//  void QVarLengthGlyphLayoutArray::resize(int totalGlyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QVarLengthGlyphLayoutArray6resizeEi(
    QVarLengthGlyphLayoutArray *self,
    int totalGlyphs) {
  self->resize(totalGlyphs);
}

//  QVarLengthGlyphLayoutArray::~QVarLengthGlyphLayoutArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QVarLengthGlyphLayoutArrayD1Ev(
    QVarLengthGlyphLayoutArray *self) {
  delete self;
}

//  QVarLengthGlyphLayoutArray as the QGlyphLayout it is built on
extern "C" Q_DECL_EXPORT
QGlyphLayout *ritual_cast_QVarLengthGlyphLayoutArray_QGlyphLayout(
    QVarLengthGlyphLayoutArray *self) {
  return static_cast<QGlyphLayout *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVarLengthGlyphLayoutArray::QVarLengthGlyphLayoutArray(const
//      QVarLengthGlyphLayoutArray &other)
extern "C" Q_DECL_EXPORT
QVarLengthGlyphLayoutArray *ritual_ZN26QVarLengthGlyphLayoutArrayC1ERKS_(
    const QVarLengthGlyphLayoutArray *other) {
  return new QVarLengthGlyphLayoutArray(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVarLengthGlyphLayoutArray, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVarLengthGlyphLayoutArray() {
  return new QMetaType(QMetaType::fromType<QVarLengthGlyphLayoutArray>());
}
