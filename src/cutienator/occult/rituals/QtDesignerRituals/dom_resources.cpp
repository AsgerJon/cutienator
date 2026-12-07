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

//  DomResources::DomResources()
extern "C" Q_DECL_EXPORT
DomResources *ritual_ZN12DomResourcesC1Ev() {
  return new DomResources();
}

//  DomResources::~DomResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomResourcesD1Ev(DomResources *self) {
  delete self;
}

//  void DomResources::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomResources4readER16QXmlStreamReader(
    DomResources *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResources::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12DomResources5writeER16QXmlStreamWriterRK7QString(
    const DomResources *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomResources::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12DomResources16hasAttributeNameEv(const DomResources *self) {
  return self->hasAttributeName();
}

//  QString DomResources::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12DomResources13attributeNameEv(
    const DomResources *self) {
  return new QString(self->attributeName());
}

//  void DomResources::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomResources16setAttributeNameERK7QString(
    DomResources *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomResources::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomResources18clearAttributeNameEv(DomResources *self) {
  self->clearAttributeName();
}

//  QList<DomResource *> DomResources::elementInclude() const
extern "C" Q_DECL_EXPORT
QList<DomResource *> *ritual_ZNK12DomResources14elementIncludeEv(
    const DomResources *self) {
  return new QList<DomResource *>(self->elementInclude());
}

//  void DomResources::setElementInclude(const QList<DomResource *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomResources17setElementIncludeERK5QListIP11DomResourceE(
    DomResources *self,
    const QList<DomResource *> *a) {
  self->setElementInclude(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomResources::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_12DomResources11m_attr_name(DomResources *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomResources::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_12DomResources11m_attr_name(
    DomResources *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomResources::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_12DomResources15m_has_attr_name(DomResources *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomResources::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_12DomResources15m_has_attr_name(
    DomResources *self,
    bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member uint DomResources::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_12DomResources10m_children(DomResources *self) {
  return self->m_children;
}

//  writes the data member uint DomResources::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_12DomResources10m_children(DomResources *self, uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomResource *> DomResources::m_include
extern "C" Q_DECL_EXPORT
QList<DomResource *> *ritual_get_12DomResources9m_include(
    DomResources *self) {
  return &self->m_include;
}

//  writes the data member QList<DomResource *> DomResources::m_include
extern "C" Q_DECL_EXPORT
void ritual_set_12DomResources9m_include(
    DomResources *self,
    const QList<DomResource *> *value) {
  self->m_include = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomResources, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomResources() {
  return new QMetaType(QMetaType::fromType<DomResources>());
}
