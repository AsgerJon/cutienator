//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_rhi_set_vertex_bindings and
//  ritual_cute_rhi_set_vertex_attributes.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>

//  QRhiVertexInputLayout::QRhiVertexInputLayout()
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_ZN21QRhiVertexInputLayoutC1Ev() {
  return new QRhiVertexInputLayout();
}

//  void QRhiVertexInputLayout::setBindings(std::initializer_list<QRhiVertexI
//      nputBinding> list)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRhiVertexInputLayout11setBindingsESt16initializer_listI22QRhiVertexInputBindingE(
    QRhiVertexInputLayout *self,
    const std::initializer_list<QRhiVertexInputBinding> *list) {
  self->setBindings(*list);
}

//  const QRhiVertexInputBinding *QRhiVertexInputLayout::cbeginBindings()
//      const
extern "C" Q_DECL_EXPORT
const QRhiVertexInputBinding *ritual_ZNK21QRhiVertexInputLayout14cbeginBindingsEv(
    const QRhiVertexInputLayout *self) {
  return self->cbeginBindings();
}

//  const QRhiVertexInputBinding *QRhiVertexInputLayout::cendBindings() const
extern "C" Q_DECL_EXPORT
const QRhiVertexInputBinding *ritual_ZNK21QRhiVertexInputLayout12cendBindingsEv(
    const QRhiVertexInputLayout *self) {
  return self->cendBindings();
}

//  const QRhiVertexInputBinding *QRhiVertexInputLayout::bindingAt(qsizetype
//      index) const
extern "C" Q_DECL_EXPORT
const QRhiVertexInputBinding *ritual_ZNK21QRhiVertexInputLayout9bindingAtEx(
    const QRhiVertexInputLayout *self,
    qsizetype index) {
  return self->bindingAt(index);
}

//  qsizetype QRhiVertexInputLayout::bindingCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK21QRhiVertexInputLayout12bindingCountEv(
    const QRhiVertexInputLayout *self) {
  return self->bindingCount();
}

//  void QRhiVertexInputLayout::setAttributes(std::initializer_list<QRhiVerte
//      xInputAttribute> list)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRhiVertexInputLayout13setAttributesESt16initializer_listI24QRhiVertexInputAttributeE(
    QRhiVertexInputLayout *self,
    const std::initializer_list<QRhiVertexInputAttribute> *list) {
  self->setAttributes(*list);
}

//  const QRhiVertexInputAttribute *QRhiVertexInputLayout::cbeginAttributes()
//      const
extern "C" Q_DECL_EXPORT
const QRhiVertexInputAttribute *ritual_ZNK21QRhiVertexInputLayout16cbeginAttributesEv(
    const QRhiVertexInputLayout *self) {
  return self->cbeginAttributes();
}

//  const QRhiVertexInputAttribute *QRhiVertexInputLayout::cendAttributes()
//      const
extern "C" Q_DECL_EXPORT
const QRhiVertexInputAttribute *ritual_ZNK21QRhiVertexInputLayout14cendAttributesEv(
    const QRhiVertexInputLayout *self) {
  return self->cendAttributes();
}

//  const QRhiVertexInputAttribute
//      *QRhiVertexInputLayout::attributeAt(qsizetype index) const
extern "C" Q_DECL_EXPORT
const QRhiVertexInputAttribute *ritual_ZNK21QRhiVertexInputLayout11attributeAtEx(
    const QRhiVertexInputLayout *self,
    qsizetype index) {
  return self->attributeAt(index);
}

//  qsizetype QRhiVertexInputLayout::attributeCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK21QRhiVertexInputLayout14attributeCountEv(
    const QRhiVertexInputLayout *self) {
  return self->attributeCount();
}

//  bool operator==(const QRhiVertexInputLayout &a, const
//      QRhiVertexInputLayout &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK21QRhiVertexInputLayoutS1_(
    const QRhiVertexInputLayout *a,
    const QRhiVertexInputLayout *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QRhiVertexInputLayout &a, const
//      QRhiVertexInputLayout &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK21QRhiVertexInputLayoutS1_(
    const QRhiVertexInputLayout *a,
    const QRhiVertexInputLayout *b) {
  return operator!=(*a, *b);
}

//  QDebug operator<<(QDebug a0, const QRhiVertexInputLayout &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK21QRhiVertexInputLayout(
    const QDebug *a0,
    const QRhiVertexInputLayout *a1) {
  return new QDebug(operator<<(*a0, *a1));
}

//  QRhiVertexInputLayout::~QRhiVertexInputLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRhiVertexInputLayoutD1Ev(QRhiVertexInputLayout *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiVertexInputLayout::QRhiVertexInputLayout(const QRhiVertexInputLayout
//      &other)
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_ZN21QRhiVertexInputLayoutC1ERKS_(
    const QRhiVertexInputLayout *other) {
  return new QRhiVertexInputLayout(*other);
}

//  QRhiVertexInputLayout::setBindings<InputIterator>(first, last),
//  written by hand on 2026-12-06. Python hands the addresses of the objects
//  of one iterable and their count; Qt's template runs over copies made
//  here and copies each into Qt's own container, so Python keeps its own.
//  The copies are made first: Qt's template empties its container before
//  it reads, and an object handed over may live in that very container,
//  as one that 'bindingAt' gave.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_vertex_bindings(
    QRhiVertexInputLayout *self,
    const QRhiVertexInputBinding *const *items,
    qsizetype count) {
  QVarLengthArray<QRhiVertexInputBinding, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*items[i]);
  self->setBindings(copies.cbegin(), copies.cend());
}

//  QRhiVertexInputLayout::setAttributes<InputIterator>(first, last),
//  written by hand on 2026-12-06. Python hands the addresses of the objects
//  of one iterable and their count; Qt's template runs over copies made
//  here and copies each into Qt's own container, so Python keeps its own.
//  The copies are made first: Qt's template empties its container before
//  it reads, and an object handed over may live in that very container,
//  as one that 'attributeAt' gave.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_vertex_attributes(
    QRhiVertexInputLayout *self,
    const QRhiVertexInputAttribute *const *items,
    qsizetype count) {
  QVarLengthArray<QRhiVertexInputAttribute, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*items[i]);
  self->setAttributes(copies.cbegin(), copies.cend());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiVertexInputLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVertexInputLayout() {
  return new QMetaType(QMetaType::fromType<QRhiVertexInputLayout>());
}
