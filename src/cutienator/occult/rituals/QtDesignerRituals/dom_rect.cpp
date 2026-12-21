//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomRect, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomRect::DomRect()
extern "C" Q_DECL_EXPORT
DomRect *ritual_cute_dom_rect_new() {
  return new DomRect();
}

//  DomRect::~DomRect()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_delete(DomRect *self) {
  delete self;
}

//  void DomRect::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_read(DomRect *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomRect::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_write(
    const DomRect *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomRect::elementX() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_rect_elementX(const DomRect *self) {
  return self->elementX();
}

//  void DomRect::setElementX(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_setElementX(DomRect *self, int a) {
  self->setElementX(a);
}

//  bool DomRect::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_hasElementX(const DomRect *self) {
  return self->hasElementX();
}

//  void DomRect::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_clearElementX(DomRect *self) {
  self->clearElementX();
}

//  int DomRect::elementY() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_rect_elementY(const DomRect *self) {
  return self->elementY();
}

//  void DomRect::setElementY(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_setElementY(DomRect *self, int a) {
  self->setElementY(a);
}

//  bool DomRect::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_hasElementY(const DomRect *self) {
  return self->hasElementY();
}

//  void DomRect::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_clearElementY(DomRect *self) {
  self->clearElementY();
}

//  int DomRect::elementWidth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_rect_elementWidth(const DomRect *self) {
  return self->elementWidth();
}

//  void DomRect::setElementWidth(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_setElementWidth(DomRect *self, int a) {
  self->setElementWidth(a);
}

//  bool DomRect::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_hasElementWidth(const DomRect *self) {
  return self->hasElementWidth();
}

//  void DomRect::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_clearElementWidth(DomRect *self) {
  self->clearElementWidth();
}

//  int DomRect::elementHeight() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_rect_elementHeight(const DomRect *self) {
  return self->elementHeight();
}

//  void DomRect::setElementHeight(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_setElementHeight(DomRect *self, int a) {
  self->setElementHeight(a);
}

//  bool DomRect::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_rect_hasElementHeight(const DomRect *self) {
  return self->hasElementHeight();
}

//  void DomRect::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_rect_clearElementHeight(DomRect *self) {
  self->clearElementHeight();
}
