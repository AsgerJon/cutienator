//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVertexInputAttribute::QRhiVertexInputAttribute()
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_ZN24QRhiVertexInputAttributeC1Ev() {
  return new QRhiVertexInputAttribute();
}

//  QRhiVertexInputAttribute::QRhiVertexInputAttribute(int binding, int
//      location, Format format, quint32 offset, int matrixSlice)
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_ZN24QRhiVertexInputAttributeC1EiiNS_6FormatEji(
    int binding,
    int location,
    QRhiVertexInputAttribute::Format format,
    quint32 offset,
    int matrixSlice) {
  return new QRhiVertexInputAttribute(
      binding,
      location,
      format,
      offset,
      matrixSlice);
}

//  int QRhiVertexInputAttribute::binding() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QRhiVertexInputAttribute7bindingEv(
    const QRhiVertexInputAttribute *self) {
  return self->binding();
}

//  void QRhiVertexInputAttribute::setBinding(int b)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRhiVertexInputAttribute10setBindingEi(
    QRhiVertexInputAttribute *self,
    int b) {
  self->setBinding(b);
}

//  int QRhiVertexInputAttribute::location() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QRhiVertexInputAttribute8locationEv(
    const QRhiVertexInputAttribute *self) {
  return self->location();
}

//  void QRhiVertexInputAttribute::setLocation(int loc)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRhiVertexInputAttribute11setLocationEi(
    QRhiVertexInputAttribute *self,
    int loc) {
  self->setLocation(loc);
}

//  Format QRhiVertexInputAttribute::format() const
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute::Format ritual_ZNK24QRhiVertexInputAttribute6formatEv(
    const QRhiVertexInputAttribute *self) {
  return self->format();
}

//  void QRhiVertexInputAttribute::setFormat(Format f)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRhiVertexInputAttribute9setFormatENS_6FormatE(
    QRhiVertexInputAttribute *self,
    QRhiVertexInputAttribute::Format f) {
  self->setFormat(f);
}

//  quint32 QRhiVertexInputAttribute::offset() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK24QRhiVertexInputAttribute6offsetEv(
    const QRhiVertexInputAttribute *self) {
  return self->offset();
}

//  void QRhiVertexInputAttribute::setOffset(quint32 ofs)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRhiVertexInputAttribute9setOffsetEj(
    QRhiVertexInputAttribute *self,
    quint32 ofs) {
  self->setOffset(ofs);
}

//  int QRhiVertexInputAttribute::matrixSlice() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QRhiVertexInputAttribute11matrixSliceEv(
    const QRhiVertexInputAttribute *self) {
  return self->matrixSlice();
}

//  void QRhiVertexInputAttribute::setMatrixSlice(int slice)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRhiVertexInputAttribute14setMatrixSliceEi(
    QRhiVertexInputAttribute *self,
    int slice) {
  self->setMatrixSlice(slice);
}

//  bool operator==(const QRhiVertexInputAttribute &a, const
//      QRhiVertexInputAttribute &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK24QRhiVertexInputAttributeS1_(
    const QRhiVertexInputAttribute *a,
    const QRhiVertexInputAttribute *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QRhiVertexInputAttribute &a, const
//      QRhiVertexInputAttribute &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK24QRhiVertexInputAttributeS1_(
    const QRhiVertexInputAttribute *a,
    const QRhiVertexInputAttribute *b) {
  return operator!=(*a, *b);
}

//  QRhiVertexInputAttribute::~QRhiVertexInputAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QRhiVertexInputAttributeD1Ev(
    QRhiVertexInputAttribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiVertexInputAttribute::QRhiVertexInputAttribute(const
//      QRhiVertexInputAttribute &other)
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_ZN24QRhiVertexInputAttributeC1ERKS_(
    const QRhiVertexInputAttribute *other) {
  return new QRhiVertexInputAttribute(*other);
}

//  reads the data member int QRhiVertexInputAttribute::m_binding
extern "C" Q_DECL_EXPORT
int ritual_get_24QRhiVertexInputAttribute9m_binding(
    QRhiVertexInputAttribute *self) {
  return self->m_binding;
}

//  writes the data member int QRhiVertexInputAttribute::m_binding
extern "C" Q_DECL_EXPORT
void ritual_set_24QRhiVertexInputAttribute9m_binding(
    QRhiVertexInputAttribute *self,
    int value) {
  self->m_binding = value;
}

//  reads the data member int QRhiVertexInputAttribute::m_location
extern "C" Q_DECL_EXPORT
int ritual_get_24QRhiVertexInputAttribute10m_location(
    QRhiVertexInputAttribute *self) {
  return self->m_location;
}

//  writes the data member int QRhiVertexInputAttribute::m_location
extern "C" Q_DECL_EXPORT
void ritual_set_24QRhiVertexInputAttribute10m_location(
    QRhiVertexInputAttribute *self,
    int value) {
  self->m_location = value;
}

//  reads the data member Format QRhiVertexInputAttribute::m_format
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute::Format ritual_get_24QRhiVertexInputAttribute8m_format(
    QRhiVertexInputAttribute *self) {
  return self->m_format;
}

//  writes the data member Format QRhiVertexInputAttribute::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_24QRhiVertexInputAttribute8m_format(
    QRhiVertexInputAttribute *self,
    QRhiVertexInputAttribute::Format value) {
  self->m_format = value;
}

//  reads the data member quint32 QRhiVertexInputAttribute::m_offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_24QRhiVertexInputAttribute8m_offset(
    QRhiVertexInputAttribute *self) {
  return self->m_offset;
}

//  writes the data member quint32 QRhiVertexInputAttribute::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_24QRhiVertexInputAttribute8m_offset(
    QRhiVertexInputAttribute *self,
    quint32 value) {
  self->m_offset = value;
}

//  reads the data member int QRhiVertexInputAttribute::m_matrixSlice
extern "C" Q_DECL_EXPORT
int ritual_get_24QRhiVertexInputAttribute13m_matrixSlice(
    QRhiVertexInputAttribute *self) {
  return self->m_matrixSlice;
}

//  writes the data member int QRhiVertexInputAttribute::m_matrixSlice
extern "C" Q_DECL_EXPORT
void ritual_set_24QRhiVertexInputAttribute13m_matrixSlice(
    QRhiVertexInputAttribute *self,
    int value) {
  self->m_matrixSlice = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiVertexInputAttribute, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVertexInputAttribute() {
  return new QMetaType(QMetaType::fromType<QRhiVertexInputAttribute>());
}
