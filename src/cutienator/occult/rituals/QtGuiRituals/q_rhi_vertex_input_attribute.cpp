//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiVertexInputAttribute, where in a buffer of corners one input
//  of the vertex shader lies. Qt declares it in 'rhi/qrhi.h' and takes
//  its objects in 'QRhiVertexInputLayout::setAttributes'. The dev tooling
//  writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiVertexInputAttribute::QRhiVertexInputAttribute()
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_cute_rhi_vertex_attribute_new() {
  return new QRhiVertexInputAttribute();
}

//  QRhiVertexInputAttribute::QRhiVertexInputAttribute(int binding, int
//      location, Format format, quint32 offset, int matrixSlice)
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_cute_rhi_vertex_attribute_new_of(
    int binding,
    int location,
    int format,
    quint32 offset,
    int matrixSlice) {
  return new QRhiVertexInputAttribute(
      binding, location,
      static_cast<QRhiVertexInputAttribute::Format>(format), offset,
      matrixSlice);
}

//  QRhiVertexInputAttribute::QRhiVertexInputAttribute(const
//      QRhiVertexInputAttribute &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_cute_rhi_vertex_attribute_copy(
    const QRhiVertexInputAttribute *other) {
  return new QRhiVertexInputAttribute(*other);
}

//  QRhiVertexInputAttribute::~QRhiVertexInputAttribute(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_attribute_drop(QRhiVertexInputAttribute *self) {
  delete self;
}

//  int QRhiVertexInputAttribute::binding() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_vertex_attribute_binding(
    const QRhiVertexInputAttribute *self) {
  return self->binding();
}

//  void QRhiVertexInputAttribute::setBinding(int b)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_attribute_set_binding(
    QRhiVertexInputAttribute *self,
    int b) {
  self->setBinding(b);
}

//  int QRhiVertexInputAttribute::location() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_vertex_attribute_location(
    const QRhiVertexInputAttribute *self) {
  return self->location();
}

//  void QRhiVertexInputAttribute::setLocation(int loc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_attribute_set_location(
    QRhiVertexInputAttribute *self,
    int loc) {
  self->setLocation(loc);
}

//  Format QRhiVertexInputAttribute::format() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_vertex_attribute_format(
    const QRhiVertexInputAttribute *self) {
  return static_cast<int>(self->format());
}

//  void QRhiVertexInputAttribute::setFormat(Format f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_attribute_set_format(
    QRhiVertexInputAttribute *self,
    int f) {
  self->setFormat(static_cast<QRhiVertexInputAttribute::Format>(f));
}

//  quint32 QRhiVertexInputAttribute::offset() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vertex_attribute_offset(
    const QRhiVertexInputAttribute *self) {
  return self->offset();
}

//  void QRhiVertexInputAttribute::setOffset(quint32 ofs)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_attribute_set_offset(
    QRhiVertexInputAttribute *self,
    quint32 ofs) {
  self->setOffset(ofs);
}

//  int QRhiVertexInputAttribute::matrixSlice() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_vertex_attribute_matrix_slice(
    const QRhiVertexInputAttribute *self) {
  return self->matrixSlice();
}

//  void QRhiVertexInputAttribute::setMatrixSlice(int slice)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_attribute_set_matrix_slice(
    QRhiVertexInputAttribute *self,
    int slice) {
  self->setMatrixSlice(slice);
}

//  bool operator==(const QRhiVertexInputAttribute &a, const
//      QRhiVertexInputAttribute &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_vertex_attribute_equal(
    const QRhiVertexInputAttribute *a,
    const QRhiVertexInputAttribute *b) {
  return *a == *b;
}

//  the QMetaType of QRhiVertexInputAttribute,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVertexInputAttribute() {
  return new QMetaType(QMetaType::fromType<QRhiVertexInputAttribute>());
}

