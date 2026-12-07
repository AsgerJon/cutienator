//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomRectF::DomRectF()
extern "C" Q_DECL_EXPORT
DomRectF *ritual_ZN8DomRectFC1Ev() {
  return new DomRectF();
}

//  DomRectF::~DomRectF()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectFD1Ev(DomRectF *self) {
  delete self;
}

//  void DomRectF::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF4readER16QXmlStreamReader(
    DomRectF *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomRectF::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8DomRectF5writeER16QXmlStreamWriterRK7QString(
    const DomRectF *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  double DomRectF::elementX() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK8DomRectF8elementXEv(const DomRectF *self) {
  return self->elementX();
}

//  void DomRectF::setElementX(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF11setElementXEd(DomRectF *self, double a) {
  self->setElementX(a);
}

//  bool DomRectF::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8DomRectF11hasElementXEv(const DomRectF *self) {
  return self->hasElementX();
}

//  void DomRectF::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF13clearElementXEv(DomRectF *self) {
  self->clearElementX();
}

//  double DomRectF::elementY() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK8DomRectF8elementYEv(const DomRectF *self) {
  return self->elementY();
}

//  void DomRectF::setElementY(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF11setElementYEd(DomRectF *self, double a) {
  self->setElementY(a);
}

//  bool DomRectF::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8DomRectF11hasElementYEv(const DomRectF *self) {
  return self->hasElementY();
}

//  void DomRectF::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF13clearElementYEv(DomRectF *self) {
  self->clearElementY();
}

//  double DomRectF::elementWidth() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK8DomRectF12elementWidthEv(const DomRectF *self) {
  return self->elementWidth();
}

//  void DomRectF::setElementWidth(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF15setElementWidthEd(DomRectF *self, double a) {
  self->setElementWidth(a);
}

//  bool DomRectF::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8DomRectF15hasElementWidthEv(const DomRectF *self) {
  return self->hasElementWidth();
}

//  void DomRectF::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF17clearElementWidthEv(DomRectF *self) {
  self->clearElementWidth();
}

//  double DomRectF::elementHeight() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK8DomRectF13elementHeightEv(const DomRectF *self) {
  return self->elementHeight();
}

//  void DomRectF::setElementHeight(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF16setElementHeightEd(DomRectF *self, double a) {
  self->setElementHeight(a);
}

//  bool DomRectF::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8DomRectF16hasElementHeightEv(const DomRectF *self) {
  return self->hasElementHeight();
}

//  void DomRectF::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomRectF18clearElementHeightEv(DomRectF *self) {
  self->clearElementHeight();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomRectF::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_8DomRectF10m_children(DomRectF *self) {
  return self->m_children;
}

//  writes the data member uint DomRectF::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_8DomRectF10m_children(DomRectF *self, uint value) {
  self->m_children = value;
}

//  reads the data member double DomRectF::m_x
extern "C" Q_DECL_EXPORT
double ritual_get_8DomRectF3m_x(DomRectF *self) {
  return self->m_x;
}

//  writes the data member double DomRectF::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_8DomRectF3m_x(DomRectF *self, double value) {
  self->m_x = value;
}

//  reads the data member double DomRectF::m_y
extern "C" Q_DECL_EXPORT
double ritual_get_8DomRectF3m_y(DomRectF *self) {
  return self->m_y;
}

//  writes the data member double DomRectF::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_8DomRectF3m_y(DomRectF *self, double value) {
  self->m_y = value;
}

//  reads the data member double DomRectF::m_width
extern "C" Q_DECL_EXPORT
double ritual_get_8DomRectF7m_width(DomRectF *self) {
  return self->m_width;
}

//  writes the data member double DomRectF::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_8DomRectF7m_width(DomRectF *self, double value) {
  self->m_width = value;
}

//  reads the data member double DomRectF::m_height
extern "C" Q_DECL_EXPORT
double ritual_get_8DomRectF8m_height(DomRectF *self) {
  return self->m_height;
}

//  writes the data member double DomRectF::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_8DomRectF8m_height(DomRectF *self, double value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomRectF, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomRectF() {
  return new QMetaType(QMetaType::fromType<DomRectF>());
}
