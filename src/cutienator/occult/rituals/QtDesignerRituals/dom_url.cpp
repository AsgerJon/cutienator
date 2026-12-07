//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomUrl::DomUrl()
extern "C" Q_DECL_EXPORT
DomUrl *ritual_ZN6DomUrlC1Ev() {
  return new DomUrl();
}

//  DomUrl::~DomUrl()
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomUrlD1Ev(DomUrl *self) {
  delete self;
}

//  void DomUrl::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomUrl4readER16QXmlStreamReader(
    DomUrl *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomUrl::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK6DomUrl5writeER16QXmlStreamWriterRK7QString(
    const DomUrl *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  DomString *DomUrl::elementString() const
extern "C" Q_DECL_EXPORT
DomString *ritual_ZNK6DomUrl13elementStringEv(const DomUrl *self) {
  return self->elementString();
}

//  DomString *DomUrl::takeElementString()
extern "C" Q_DECL_EXPORT
DomString *ritual_ZN6DomUrl17takeElementStringEv(DomUrl *self) {
  return self->takeElementString();
}

//  void DomUrl::setElementString(DomString *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomUrl16setElementStringEP9DomString(
    DomUrl *self,
    DomString *a) {
  self->setElementString(a);
}

//  bool DomUrl::hasElementString() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6DomUrl16hasElementStringEv(const DomUrl *self) {
  return self->hasElementString();
}

//  void DomUrl::clearElementString()
extern "C" Q_DECL_EXPORT
void ritual_ZN6DomUrl18clearElementStringEv(DomUrl *self) {
  self->clearElementString();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomUrl::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_6DomUrl10m_children(DomUrl *self) {
  return self->m_children;
}

//  writes the data member uint DomUrl::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_6DomUrl10m_children(DomUrl *self, uint value) {
  self->m_children = value;
}

//  reads the data member DomString * DomUrl::m_string
extern "C" Q_DECL_EXPORT
DomString *ritual_get_6DomUrl8m_string(DomUrl *self) {
  return self->m_string;
}

//  writes the data member DomString * DomUrl::m_string
extern "C" Q_DECL_EXPORT
void ritual_set_6DomUrl8m_string(DomUrl *self, DomString *value) {
  self->m_string = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomUrl, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomUrl() {
  return new QMetaType(QMetaType::fromType<DomUrl>());
}
