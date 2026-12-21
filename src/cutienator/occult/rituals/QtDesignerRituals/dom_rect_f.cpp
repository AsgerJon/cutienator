//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomRectF, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomRectF::DomRectF()
extern "C" Q_DECL_EXPORT
DomRectF *ritual_cute_dom_rect_f_new() {
  return new DomRectF();
}

//  DomRectF::~DomRectF()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_delete(DomRectF *self) {
  delete self;
}

//  void DomRectF::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_read(DomRectF *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomRectF::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_write(
    const DomRectF *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  double DomRectF::elementX() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_rect_f_elementX(const DomRectF *self) {
  return self->elementX();
}

//  void DomRectF::setElementX(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_setElementX(DomRectF *self, double a) {
  self->setElementX(a);
}

//  bool DomRectF::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_f_hasElementX(const DomRectF *self) {
  return self->hasElementX();
}

//  void DomRectF::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_clearElementX(DomRectF *self) {
  self->clearElementX();
}

//  double DomRectF::elementY() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_rect_f_elementY(const DomRectF *self) {
  return self->elementY();
}

//  void DomRectF::setElementY(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_setElementY(DomRectF *self, double a) {
  self->setElementY(a);
}

//  bool DomRectF::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_f_hasElementY(const DomRectF *self) {
  return self->hasElementY();
}

//  void DomRectF::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_clearElementY(DomRectF *self) {
  self->clearElementY();
}

//  double DomRectF::elementWidth() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_rect_f_elementWidth(const DomRectF *self) {
  return self->elementWidth();
}

//  void DomRectF::setElementWidth(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_setElementWidth(DomRectF *self, double a) {
  self->setElementWidth(a);
}

//  bool DomRectF::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_f_hasElementWidth(const DomRectF *self) {
  return self->hasElementWidth();
}

//  void DomRectF::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_clearElementWidth(DomRectF *self) {
  self->clearElementWidth();
}

//  double DomRectF::elementHeight() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_rect_f_elementHeight(const DomRectF *self) {
  return self->elementHeight();
}

//  void DomRectF::setElementHeight(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_setElementHeight(DomRectF *self, double a) {
  self->setElementHeight(a);
}

//  bool DomRectF::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_f_hasElementHeight(const DomRectF *self) {
  return self->hasElementHeight();
}

//  void DomRectF::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_f_clearElementHeight(DomRectF *self) {
  self->clearElementHeight();
}
