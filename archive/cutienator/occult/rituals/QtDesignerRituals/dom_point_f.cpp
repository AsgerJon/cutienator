//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomPointF::DomPointF()
extern "C" Q_DECL_EXPORT
DomPointF *ritual_ZN9DomPointFC1Ev() {
  return new DomPointF();
}

//  DomPointF::~DomPointF()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomPointFD1Ev(DomPointF *self) {
  delete self;
}

//  void DomPointF::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomPointF4readER16QXmlStreamReader(
    DomPointF *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPointF::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomPointF5writeER16QXmlStreamWriterRK7QString(
    const DomPointF *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  double DomPointF::elementX() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK9DomPointF8elementXEv(const DomPointF *self) {
  return self->elementX();
}

//  void DomPointF::setElementX(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomPointF11setElementXEd(DomPointF *self, double a) {
  self->setElementX(a);
}

//  bool DomPointF::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomPointF11hasElementXEv(const DomPointF *self) {
  return self->hasElementX();
}

//  void DomPointF::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomPointF13clearElementXEv(DomPointF *self) {
  self->clearElementX();
}

//  double DomPointF::elementY() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK9DomPointF8elementYEv(const DomPointF *self) {
  return self->elementY();
}

//  void DomPointF::setElementY(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomPointF11setElementYEd(DomPointF *self, double a) {
  self->setElementY(a);
}

//  bool DomPointF::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomPointF11hasElementYEv(const DomPointF *self) {
  return self->hasElementY();
}

//  void DomPointF::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomPointF13clearElementYEv(DomPointF *self) {
  self->clearElementY();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomPointF::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_9DomPointF10m_children(DomPointF *self) {
  return self->m_children;
}

//  writes the data member uint DomPointF::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_9DomPointF10m_children(DomPointF *self, uint value) {
  self->m_children = value;
}

//  reads the data member double DomPointF::m_x
extern "C" Q_DECL_EXPORT
double ritual_get_9DomPointF3m_x(DomPointF *self) {
  return self->m_x;
}

//  writes the data member double DomPointF::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_9DomPointF3m_x(DomPointF *self, double value) {
  self->m_x = value;
}

//  reads the data member double DomPointF::m_y
extern "C" Q_DECL_EXPORT
double ritual_get_9DomPointF3m_y(DomPointF *self) {
  return self->m_y;
}

//  writes the data member double DomPointF::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_9DomPointF3m_y(DomPointF *self, double value) {
  self->m_y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomPointF, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomPointF() {
  return new QMetaType(QMetaType::fromType<DomPointF>());
}
