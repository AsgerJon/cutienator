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

//  DomRow::DomRow()
extern "C" Q_DECL_EXPORT
DomRow *ritual_ZN6DomRowC1Ev() {
  return new DomRow();
}

//  DomRow::~DomRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomRowD1Ev(DomRow *self) {
  delete self;
}

//  void DomRow::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomRow4readER16QXmlStreamReader(
    DomRow *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomRow::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK6DomRow5writeER16QXmlStreamWriterRK7QString(
    const DomRow *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomProperty *> DomRow::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK6DomRow15elementPropertyEv(
    const DomRow *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomRow::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomRow18setElementPropertyERK5QListIP11DomPropertyE(
    DomRow *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  QList<DomRow *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomRow *> *ritual_list_make_DomRow_ptr() {
  return new QList<DomRow *>();
}

//  void QList<DomRow *>::append(const DomRow * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomRow_ptr(QList<DomRow *> *self, DomRow *element) {
  self->append(element);
}

//  qsizetype QList<DomRow *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomRow_ptr(const QList<DomRow *> *self) {
  return self->size();
}

//  const DomRow * &QList<DomRow *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomRow *ritual_list_at_DomRow_ptr(
    const QList<DomRow *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomRow *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomRow_ptr(QList<DomRow *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomRow::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_6DomRow10m_children(DomRow *self) {
  return self->m_children;
}

//  writes the data member uint DomRow::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_6DomRow10m_children(DomRow *self, uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomProperty *> DomRow::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_6DomRow10m_property(DomRow *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomRow::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_6DomRow10m_property(
    DomRow *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomRow, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomRow() {
  return new QMetaType(QMetaType::fromType<DomRow>());
}

//  the QMetaType of QList<DomRow *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomRow_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomRow *>>());
}

//  the QMetaSequence of QList<DomRow *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomRow_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomRow *>>());
}
