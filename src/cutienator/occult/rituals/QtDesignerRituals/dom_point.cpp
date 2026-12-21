//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomPoint, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomPoint::DomPoint()
extern "C" Q_DECL_EXPORT
DomPoint *ritual_cute_dom_point_new() {
  return new DomPoint();
}

//  DomPoint::~DomPoint()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_delete(DomPoint *self) {
  delete self;
}

//  void DomPoint::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_read(DomPoint *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPoint::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_write(
    const DomPoint *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomPoint::elementX() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_point_elementX(const DomPoint *self) {
  return self->elementX();
}

//  void DomPoint::setElementX(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_setElementX(DomPoint *self, int a) {
  self->setElementX(a);
}

//  bool DomPoint::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_point_hasElementX(const DomPoint *self) {
  return self->hasElementX();
}

//  void DomPoint::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_clearElementX(DomPoint *self) {
  self->clearElementX();
}

//  int DomPoint::elementY() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_point_elementY(const DomPoint *self) {
  return self->elementY();
}

//  void DomPoint::setElementY(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_setElementY(DomPoint *self, int a) {
  self->setElementY(a);
}

//  bool DomPoint::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_point_hasElementY(const DomPoint *self) {
  return self->hasElementY();
}

//  void DomPoint::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_point_clearElementY(DomPoint *self) {
  self->clearElementY();
}
