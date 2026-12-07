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

//  DomPropertyToolTip::DomPropertyToolTip()
extern "C" Q_DECL_EXPORT
DomPropertyToolTip *ritual_ZN18DomPropertyToolTipC1Ev() {
  return new DomPropertyToolTip();
}

//  DomPropertyToolTip::~DomPropertyToolTip()
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomPropertyToolTipD1Ev(DomPropertyToolTip *self) {
  delete self;
}

//  void DomPropertyToolTip::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomPropertyToolTip4readER16QXmlStreamReader(
    DomPropertyToolTip *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPropertyToolTip::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18DomPropertyToolTip5writeER16QXmlStreamWriterRK7QString(
    const DomPropertyToolTip *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomPropertyToolTip::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18DomPropertyToolTip16hasAttributeNameEv(
    const DomPropertyToolTip *self) {
  return self->hasAttributeName();
}

//  QString DomPropertyToolTip::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18DomPropertyToolTip13attributeNameEv(
    const DomPropertyToolTip *self) {
  return new QString(self->attributeName());
}

//  void DomPropertyToolTip::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomPropertyToolTip16setAttributeNameERK7QString(
    DomPropertyToolTip *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomPropertyToolTip::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomPropertyToolTip18clearAttributeNameEv(
    DomPropertyToolTip *self) {
  self->clearAttributeName();
}

//  QList<DomPropertyToolTip *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomPropertyToolTip *> *ritual_list_make_DomPropertyToolTip_ptr() {
  return new QList<DomPropertyToolTip *>();
}

//  void QList<DomPropertyToolTip *>::append(const DomPropertyToolTip *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomPropertyToolTip_ptr(
    QList<DomPropertyToolTip *> *self,
    DomPropertyToolTip *element) {
  self->append(element);
}

//  qsizetype QList<DomPropertyToolTip *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomPropertyToolTip_ptr(
    const QList<DomPropertyToolTip *> *self) {
  return self->size();
}

//  const DomPropertyToolTip * &QList<DomPropertyToolTip *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
DomPropertyToolTip *ritual_list_at_DomPropertyToolTip_ptr(
    const QList<DomPropertyToolTip *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomPropertyToolTip *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomPropertyToolTip_ptr(
    QList<DomPropertyToolTip *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomPropertyToolTip::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18DomPropertyToolTip11m_attr_name(
    DomPropertyToolTip *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomPropertyToolTip::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_18DomPropertyToolTip11m_attr_name(
    DomPropertyToolTip *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomPropertyToolTip::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_18DomPropertyToolTip15m_has_attr_name(
    DomPropertyToolTip *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomPropertyToolTip::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_18DomPropertyToolTip15m_has_attr_name(
    DomPropertyToolTip *self,
    bool value) {
  self->m_has_attr_name = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomPropertyToolTip, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomPropertyToolTip() {
  return new QMetaType(QMetaType::fromType<DomPropertyToolTip>());
}

//  the QMetaType of QList<DomPropertyToolTip *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomPropertyToolTip_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomPropertyToolTip *>>());
}

//  the QMetaSequence of QList<DomPropertyToolTip *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomPropertyToolTip_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomPropertyToolTip *>>());
}
