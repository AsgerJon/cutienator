//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  DomItem::DomItem()
extern "C" Q_DECL_EXPORT
DomItem *ritual_ZN7DomItemC1Ev() {
  return new DomItem();
}

//  DomItem::~DomItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItemD1Ev(DomItem *self) {
  delete self;
}

//  void DomItem::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem4readER16QXmlStreamReader(
    DomItem *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomItem::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomItem5writeER16QXmlStreamWriterRK7QString(
    const DomItem *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomItem::hasAttributeRow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomItem15hasAttributeRowEv(const DomItem *self) {
  return self->hasAttributeRow();
}

//  int DomItem::attributeRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomItem12attributeRowEv(const DomItem *self) {
  return self->attributeRow();
}

//  void DomItem::setAttributeRow(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem15setAttributeRowEi(DomItem *self, int a) {
  self->setAttributeRow(a);
}

//  void DomItem::clearAttributeRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem17clearAttributeRowEv(DomItem *self) {
  self->clearAttributeRow();
}

//  bool DomItem::hasAttributeColumn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomItem18hasAttributeColumnEv(const DomItem *self) {
  return self->hasAttributeColumn();
}

//  int DomItem::attributeColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomItem15attributeColumnEv(const DomItem *self) {
  return self->attributeColumn();
}

//  void DomItem::setAttributeColumn(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem18setAttributeColumnEi(DomItem *self, int a) {
  self->setAttributeColumn(a);
}

//  void DomItem::clearAttributeColumn()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem20clearAttributeColumnEv(DomItem *self) {
  self->clearAttributeColumn();
}

//  QList<DomProperty *> DomItem::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK7DomItem15elementPropertyEv(
    const DomItem *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomItem::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem18setElementPropertyERK5QListIP11DomPropertyE(
    DomItem *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  QList<DomItem *> DomItem::elementItem() const
extern "C" Q_DECL_EXPORT
QList<DomItem *> *ritual_ZNK7DomItem11elementItemEv(const DomItem *self) {
  return new QList<DomItem *>(self->elementItem());
}

//  void DomItem::setElementItem(const QList<DomItem *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomItem14setElementItemERK5QListIPS_E(
    DomItem *self,
    const QList<DomItem *> *a) {
  self->setElementItem(*a);
}

//  QList<DomItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomItem *> *ritual_list_make_DomItem_ptr() {
  return new QList<DomItem *>();
}

//  void QList<DomItem *>::append(const DomItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomItem_ptr(QList<DomItem *> *self, DomItem *element) {
  self->append(element);
}

//  qsizetype QList<DomItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomItem_ptr(const QList<DomItem *> *self) {
  return self->size();
}

//  const DomItem * &QList<DomItem *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomItem *ritual_list_at_DomItem_ptr(
    const QList<DomItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomItem_ptr(QList<DomItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int DomItem::m_attr_row
extern "C" Q_DECL_EXPORT
int ritual_get_7DomItem10m_attr_row(DomItem *self) {
  return self->m_attr_row;
}

//  writes the data member int DomItem::m_attr_row
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem10m_attr_row(DomItem *self, int value) {
  self->m_attr_row = value;
}

//  reads the data member bool DomItem::m_has_attr_row
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomItem14m_has_attr_row(DomItem *self) {
  return self->m_has_attr_row;
}

//  writes the data member bool DomItem::m_has_attr_row
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem14m_has_attr_row(DomItem *self, bool value) {
  self->m_has_attr_row = value;
}

//  reads the data member int DomItem::m_attr_column
extern "C" Q_DECL_EXPORT
int ritual_get_7DomItem13m_attr_column(DomItem *self) {
  return self->m_attr_column;
}

//  writes the data member int DomItem::m_attr_column
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem13m_attr_column(DomItem *self, int value) {
  self->m_attr_column = value;
}

//  reads the data member bool DomItem::m_has_attr_column
extern "C" Q_DECL_EXPORT
bool ritual_get_7DomItem17m_has_attr_column(DomItem *self) {
  return self->m_has_attr_column;
}

//  writes the data member bool DomItem::m_has_attr_column
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem17m_has_attr_column(DomItem *self, bool value) {
  self->m_has_attr_column = value;
}

//  reads the data member uint DomItem::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomItem10m_children(DomItem *self) {
  return self->m_children;
}

//  writes the data member uint DomItem::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem10m_children(DomItem *self, uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomProperty *> DomItem::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_7DomItem10m_property(DomItem *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomItem::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem10m_property(
    DomItem *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  reads the data member QList<DomItem *> DomItem::m_item
extern "C" Q_DECL_EXPORT
QList<DomItem *> *ritual_get_7DomItem6m_item(DomItem *self) {
  return &self->m_item;
}

//  writes the data member QList<DomItem *> DomItem::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_7DomItem6m_item(
    DomItem *self,
    const QList<DomItem *> *value) {
  self->m_item = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomItem() {
  return new QMetaType(QMetaType::fromType<DomItem>());
}

//  the QMetaType of QList<DomItem *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomItem *>>());
}

//  the QMetaSequence of QList<DomItem *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomItem *>>());
}
