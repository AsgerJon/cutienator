//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomPointF, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomPointF::DomPointF()
extern "C" Q_DECL_EXPORT
DomPointF *ritual_cute_dom_point_f_new() {
  return new DomPointF();
}

//  DomPointF::~DomPointF()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_delete(DomPointF *self) {
  delete self;
}

//  void DomPointF::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_read(
    DomPointF *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPointF::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_write(
    const DomPointF *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  double DomPointF::elementX() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_point_f_elementX(const DomPointF *self) {
  return self->elementX();
}

//  void DomPointF::setElementX(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_setElementX(DomPointF *self, double a) {
  self->setElementX(a);
}

//  bool DomPointF::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_point_f_hasElementX(const DomPointF *self) {
  return self->hasElementX();
}

//  void DomPointF::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_clearElementX(DomPointF *self) {
  self->clearElementX();
}

//  double DomPointF::elementY() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_point_f_elementY(const DomPointF *self) {
  return self->elementY();
}

//  void DomPointF::setElementY(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_setElementY(DomPointF *self, double a) {
  self->setElementY(a);
}

//  bool DomPointF::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_point_f_hasElementY(const DomPointF *self) {
  return self->hasElementY();
}

//  void DomPointF::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_f_clearElementY(DomPointF *self) {
  self->clearElementY();
}
