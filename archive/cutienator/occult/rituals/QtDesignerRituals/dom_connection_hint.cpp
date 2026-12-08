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

//  DomConnectionHint::DomConnectionHint()
extern "C" Q_DECL_EXPORT
DomConnectionHint *ritual_ZN17DomConnectionHintC1Ev() {
  return new DomConnectionHint();
}

//  DomConnectionHint::~DomConnectionHint()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHintD1Ev(DomConnectionHint *self) {
  delete self;
}

//  void DomConnectionHint::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint4readER16QXmlStreamReader(
    DomConnectionHint *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnectionHint::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17DomConnectionHint5writeER16QXmlStreamWriterRK7QString(
    const DomConnectionHint *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomConnectionHint::hasAttributeType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomConnectionHint16hasAttributeTypeEv(
    const DomConnectionHint *self) {
  return self->hasAttributeType();
}

//  QString DomConnectionHint::attributeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DomConnectionHint13attributeTypeEv(
    const DomConnectionHint *self) {
  return new QString(self->attributeType());
}

//  void DomConnectionHint::setAttributeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint16setAttributeTypeERK7QString(
    DomConnectionHint *self,
    const QString *a) {
  self->setAttributeType(*a);
}

//  void DomConnectionHint::clearAttributeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint18clearAttributeTypeEv(
    DomConnectionHint *self) {
  self->clearAttributeType();
}

//  int DomConnectionHint::elementX() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17DomConnectionHint8elementXEv(const DomConnectionHint *self) {
  return self->elementX();
}

//  void DomConnectionHint::setElementX(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint11setElementXEi(
    DomConnectionHint *self,
    int a) {
  self->setElementX(a);
}

//  bool DomConnectionHint::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomConnectionHint11hasElementXEv(
    const DomConnectionHint *self) {
  return self->hasElementX();
}

//  void DomConnectionHint::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint13clearElementXEv(DomConnectionHint *self) {
  self->clearElementX();
}

//  int DomConnectionHint::elementY() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17DomConnectionHint8elementYEv(const DomConnectionHint *self) {
  return self->elementY();
}

//  void DomConnectionHint::setElementY(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint11setElementYEi(
    DomConnectionHint *self,
    int a) {
  self->setElementY(a);
}

//  bool DomConnectionHint::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomConnectionHint11hasElementYEv(
    const DomConnectionHint *self) {
  return self->hasElementY();
}

//  void DomConnectionHint::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomConnectionHint13clearElementYEv(DomConnectionHint *self) {
  self->clearElementY();
}

//  QList<DomConnectionHint *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomConnectionHint *> *ritual_list_make_DomConnectionHint_ptr() {
  return new QList<DomConnectionHint *>();
}

//  void QList<DomConnectionHint *>::append(const DomConnectionHint * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomConnectionHint_ptr(
    QList<DomConnectionHint *> *self,
    DomConnectionHint *element) {
  self->append(element);
}

//  qsizetype QList<DomConnectionHint *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomConnectionHint_ptr(
    const QList<DomConnectionHint *> *self) {
  return self->size();
}

//  const DomConnectionHint * &QList<DomConnectionHint *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
DomConnectionHint *ritual_list_at_DomConnectionHint_ptr(
    const QList<DomConnectionHint *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomConnectionHint *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomConnectionHint_ptr(
    QList<DomConnectionHint *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomConnectionHint::m_attr_type
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DomConnectionHint11m_attr_type(
    DomConnectionHint *self) {
  return new QString(self->m_attr_type);
}

//  writes the data member QString DomConnectionHint::m_attr_type
extern "C" Q_DECL_EXPORT
void ritual_set_17DomConnectionHint11m_attr_type(
    DomConnectionHint *self,
    const QString *value) {
  self->m_attr_type = *value;
}

//  reads the data member bool DomConnectionHint::m_has_attr_type
extern "C" Q_DECL_EXPORT
bool ritual_get_17DomConnectionHint15m_has_attr_type(
    DomConnectionHint *self) {
  return self->m_has_attr_type;
}

//  writes the data member bool DomConnectionHint::m_has_attr_type
extern "C" Q_DECL_EXPORT
void ritual_set_17DomConnectionHint15m_has_attr_type(
    DomConnectionHint *self,
    bool value) {
  self->m_has_attr_type = value;
}

//  reads the data member uint DomConnectionHint::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_17DomConnectionHint10m_children(DomConnectionHint *self) {
  return self->m_children;
}

//  writes the data member uint DomConnectionHint::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_17DomConnectionHint10m_children(
    DomConnectionHint *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member int DomConnectionHint::m_x
extern "C" Q_DECL_EXPORT
int ritual_get_17DomConnectionHint3m_x(DomConnectionHint *self) {
  return self->m_x;
}

//  writes the data member int DomConnectionHint::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_17DomConnectionHint3m_x(DomConnectionHint *self, int value) {
  self->m_x = value;
}

//  reads the data member int DomConnectionHint::m_y
extern "C" Q_DECL_EXPORT
int ritual_get_17DomConnectionHint3m_y(DomConnectionHint *self) {
  return self->m_y;
}

//  writes the data member int DomConnectionHint::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_17DomConnectionHint3m_y(DomConnectionHint *self, int value) {
  self->m_y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomConnectionHint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomConnectionHint() {
  return new QMetaType(QMetaType::fromType<DomConnectionHint>());
}

//  the QMetaType of QList<DomConnectionHint *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomConnectionHint_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomConnectionHint *>>());
}

//  the QMetaSequence of QList<DomConnectionHint *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomConnectionHint_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomConnectionHint *>>());
}
