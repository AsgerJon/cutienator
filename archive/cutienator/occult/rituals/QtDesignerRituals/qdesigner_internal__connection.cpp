//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtGui/qregion.h>
#include <QtCore/qstring.h>
#include <QtGui/qpixmap.h>
#include <cstring>

//  A qdesigner_internal::Connection that Python can take functions over in. Every qdesigner_internal::Connection
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cuteqdesigner_internal_ConnectionCall0)(const void *, int *);
typedef const QRegion * (*Cuteqdesigner_internal_ConnectionCall1)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionCall2)(const void *, QPainter *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionCall3)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionCall4)(const void *, int *);
class Cuteqdesigner_internal_Connection : public qdesigner_internal::Connection {
public:
  using qdesigner_internal::Connection::Connection;
  Cuteqdesigner_internal_Connection(const qdesigner_internal::Connection & other) : qdesigner_internal::Connection(other) {}
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18qdesigner_internal10Connection16updateVisibilityEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal10Connection6regionEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal10Connection5paintEP8QPainter")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal10Connection8insertedEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal10Connection7removedEv")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  void qdesigner_internal::Connection::updateVisibility()
  void updateVisibility() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_ConnectionCall0 call = reinterpret_cast<Cuteqdesigner_internal_ConnectionCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::Connection::updateVisibility();
  }

  //  QRegion qdesigner_internal::Connection::region() const
  QRegion region() const override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_ConnectionCall1 call = reinterpret_cast<Cuteqdesigner_internal_ConnectionCall1>(taken[1]);
      const QRegion * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return qdesigner_internal::Connection::region();
  }

  //  void qdesigner_internal::Connection::paint(QPainter *p) const
  void paint(QPainter *p) const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_ConnectionCall2 call = reinterpret_cast<Cuteqdesigner_internal_ConnectionCall2>(taken[2]);
      call(this, p, &handled);
      if (handled) return;
    }
    qdesigner_internal::Connection::paint(p);
  }

  //  void qdesigner_internal::Connection::inserted()
  void inserted() override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_ConnectionCall3 call = reinterpret_cast<Cuteqdesigner_internal_ConnectionCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::Connection::inserted();
  }

  //  void qdesigner_internal::Connection::removed()
  void removed() override {
    if (taken[4]) {
      int handled = 0;
      Cuteqdesigner_internal_ConnectionCall4 call = reinterpret_cast<Cuteqdesigner_internal_ConnectionCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::Connection::removed();
  }
};

//  qdesigner_internal::Connection::Connection(ConnectionEdit *edit)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZN18qdesigner_internal10ConnectionC1EPNS_14ConnectionEditE(
    qdesigner_internal::ConnectionEdit *edit) {
  return new Cuteqdesigner_internal_Connection(edit);
}

//  qdesigner_internal::Connection::Connection(ConnectionEdit *edit, QObject
//      *source, QObject *target)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZN18qdesigner_internal10ConnectionC1EPNS_14ConnectionEditEP7QObjectS4_(
    qdesigner_internal::ConnectionEdit *edit,
    QObject *source,
    QObject *target) {
  return new Cuteqdesigner_internal_Connection(edit, source, target);
}

//  qdesigner_internal::Connection::~Connection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10ConnectionD1Ev(
    qdesigner_internal::Connection *self) {
  delete self;
}

//  QObject *qdesigner_internal::Connection::object(EndPoint::Type type)
//      const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK18qdesigner_internal10Connection6objectENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return self->object(type);
}

//  QWidget *qdesigner_internal::Connection::widget(EndPoint::Type type)
//      const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal10Connection6widgetENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return self->widget(type);
}

//  QPoint qdesigner_internal::Connection::endPointPos(EndPoint::Type type)
//      const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK18qdesigner_internal10Connection11endPointPosENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return new QPoint(self->endPointPos(type));
}

//  QRect qdesigner_internal::Connection::endPointRect(EndPoint::Type a0)
//      const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK18qdesigner_internal10Connection12endPointRectENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type a0) {
  return new QRect(self->endPointRect(a0));
}

//  void qdesigner_internal::Connection::setEndPoint(EndPoint::Type type,
//      QObject *w, const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection11setEndPointENS_7CETypes8EndPoint4TypeEP7QObjectRK6QPoint(
    qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type,
    QObject *w,
    const QPoint *pos) {
  self->setEndPoint(type, w, *pos);
}

//  bool qdesigner_internal::Connection::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal10Connection9isVisibleEv(
    const qdesigner_internal::Connection *self) {
  return self->isVisible();
}

//  void qdesigner_internal::Connection::updateVisibility()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection16updateVisibilityEv(
    qdesigner_internal::Connection *self) {
  self->updateVisibility();
}

//  void qdesigner_internal::Connection::setVisible(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection10setVisibleEb(
    qdesigner_internal::Connection *self,
    bool b) {
  self->setVisible(b);
}

//  QRegion qdesigner_internal::Connection::region() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK18qdesigner_internal10Connection6regionEv(
    const qdesigner_internal::Connection *self) {
  return new QRegion(self->region());
}

//  bool qdesigner_internal::Connection::contains(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal10Connection8containsERK6QPoint(
    const qdesigner_internal::Connection *self,
    const QPoint *pos) {
  return self->contains(*pos);
}

//  void qdesigner_internal::Connection::paint(QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal10Connection5paintEP8QPainter(
    const qdesigner_internal::Connection *self,
    QPainter *p) {
  self->paint(p);
}

//  void qdesigner_internal::Connection::update(bool update_widgets) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal10Connection6updateEb(
    const qdesigner_internal::Connection *self,
    bool update_widgets) {
  self->update(update_widgets);
}

//  void qdesigner_internal::Connection::checkWidgets()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection12checkWidgetsEv(
    qdesigner_internal::Connection *self) {
  self->checkWidgets();
}

//  QString qdesigner_internal::Connection::label(EndPoint::Type type) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal10Connection5labelENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return new QString(self->label(type));
}

//  void qdesigner_internal::Connection::setLabel(EndPoint::Type type, const
//      QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection8setLabelENS_7CETypes8EndPoint4TypeERK7QString(
    qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type,
    const QString *text) {
  self->setLabel(type, *text);
}

//  QRect qdesigner_internal::Connection::labelRect(EndPoint::Type type)
//      const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK18qdesigner_internal10Connection9labelRectENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return new QRect(self->labelRect(type));
}

//  QPixmap qdesigner_internal::Connection::labelPixmap(EndPoint::Type type)
//      const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK18qdesigner_internal10Connection11labelPixmapENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return new QPixmap(self->labelPixmap(type));
}

//  ConnectionEdit *qdesigner_internal::Connection::edit() const
extern "C" Q_DECL_EXPORT
qdesigner_internal::ConnectionEdit *ritual_ZNK18qdesigner_internal10Connection4editEv(
    const qdesigner_internal::Connection *self) {
  return self->edit();
}

//  void qdesigner_internal::Connection::inserted()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection8insertedEv(
    qdesigner_internal::Connection *self) {
  self->inserted();
}

//  void qdesigner_internal::Connection::removed()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection7removedEv(
    qdesigner_internal::Connection *self) {
  self->removed();
}

//  void qdesigner_internal::Connection::setSource(QObject *source, const
//      QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection9setSourceEP7QObjectRK6QPoint(
    qdesigner_internal::Connection *self,
    QObject *source,
    const QPoint *pos) {
  self->setSource(source, *pos);
}

//  void qdesigner_internal::Connection::setTarget(QObject *target, const
//      QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection9setTargetEP7QObjectRK6QPoint(
    qdesigner_internal::Connection *self,
    QObject *target,
    const QPoint *pos) {
  self->setTarget(target, *pos);
}

//  void qdesigner_internal::Connection::updateKneeList()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection14updateKneeListEv(
    qdesigner_internal::Connection *self) {
  self->updateKneeList();
}

//  void qdesigner_internal::Connection::trimLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection8trimLineEv(
    qdesigner_internal::Connection *self) {
  self->trimLine();
}

//  void qdesigner_internal::Connection::updatePixmap(EndPoint::Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10Connection12updatePixmapENS_7CETypes8EndPoint4TypeE(
    qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  self->updatePixmap(type);
}

//  LineDir qdesigner_internal::Connection::labelDir(EndPoint::Type type)
//      const
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::LineDir ritual_ZNK18qdesigner_internal10Connection8labelDirENS_7CETypes8EndPoint4TypeE(
    const qdesigner_internal::Connection *self,
    qdesigner_internal::CETypes::EndPoint::Type type) {
  return self->labelDir(type);
}

//  bool qdesigner_internal::Connection::ground() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal10Connection6groundEv(
    const qdesigner_internal::Connection *self) {
  return self->ground();
}

//  QRect qdesigner_internal::Connection::groundRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK18qdesigner_internal10Connection10groundRectEv(
    const qdesigner_internal::Connection *self) {
  return new QRect(self->groundRect());
}

//  a Python function taken by a Cuteqdesigner_internal_Connection, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_Connection(
    qdesigner_internal::Connection *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_Connection *>(self)->take(key, call);
}

//  void qdesigner_internal::Connection::updateVisibility()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal10Connection16updateVisibilityEv(
    qdesigner_internal::Connection *self) {
  self->qdesigner_internal::Connection::updateVisibility();
}

//  QRegion qdesigner_internal::Connection::region() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_own_ZNK18qdesigner_internal10Connection6regionEv(
    const qdesigner_internal::Connection *self) {
  return new QRegion(self->qdesigner_internal::Connection::region());
}

//  void qdesigner_internal::Connection::paint(QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18qdesigner_internal10Connection5paintEP8QPainter(
    const qdesigner_internal::Connection *self,
    QPainter *p) {
  self->qdesigner_internal::Connection::paint(p);
}

//  void qdesigner_internal::Connection::inserted()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal10Connection8insertedEv(
    qdesigner_internal::Connection *self) {
  self->qdesigner_internal::Connection::inserted();
}

//  void qdesigner_internal::Connection::removed()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal10Connection7removedEv(
    qdesigner_internal::Connection *self) {
  self->qdesigner_internal::Connection::removed();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpolygon.h>
#include <QtCore/qlist.h>

//  qdesigner_internal::Connection::Connection(const
//      qdesigner_internal::Connection &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZN18qdesigner_internal10ConnectionC1ERKS0_(
    const qdesigner_internal::Connection *other) {
  return new Cuteqdesigner_internal_Connection(*other);
}

//  reads the data member QPoint qdesigner_internal::Connection::m_source_pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal10Connection12m_source_pos(
    qdesigner_internal::Connection *self) {
  return &self->m_source_pos;
}

//  writes the data member QPoint
//      qdesigner_internal::Connection::m_source_pos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection12m_source_pos(
    qdesigner_internal::Connection *self,
    const QPoint *value) {
  self->m_source_pos = *value;
}

//  reads the data member QPoint qdesigner_internal::Connection::m_target_pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal10Connection12m_target_pos(
    qdesigner_internal::Connection *self) {
  return &self->m_target_pos;
}

//  writes the data member QPoint
//      qdesigner_internal::Connection::m_target_pos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection12m_target_pos(
    qdesigner_internal::Connection *self,
    const QPoint *value) {
  self->m_target_pos = *value;
}

//  reads the data member QObject * qdesigner_internal::Connection::m_source
extern "C" Q_DECL_EXPORT
QObject *ritual_get_18qdesigner_internal10Connection8m_source(
    qdesigner_internal::Connection *self) {
  return self->m_source;
}

//  writes the data member QObject * qdesigner_internal::Connection::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection8m_source(
    qdesigner_internal::Connection *self,
    QObject *value) {
  self->m_source = value;
}

//  reads the data member QObject * qdesigner_internal::Connection::m_target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_18qdesigner_internal10Connection8m_target(
    qdesigner_internal::Connection *self) {
  return self->m_target;
}

//  writes the data member QObject * qdesigner_internal::Connection::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection8m_target(
    qdesigner_internal::Connection *self,
    QObject *value) {
  self->m_target = value;
}

//  reads the data member QList<QPoint>
//      qdesigner_internal::Connection::m_knee_list
extern "C" Q_DECL_EXPORT
QList<QPoint> *ritual_get_18qdesigner_internal10Connection11m_knee_list(
    qdesigner_internal::Connection *self) {
  return &self->m_knee_list;
}

//  writes the data member QList<QPoint>
//      qdesigner_internal::Connection::m_knee_list
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection11m_knee_list(
    qdesigner_internal::Connection *self,
    const QList<QPoint> *value) {
  self->m_knee_list = *value;
}

//  reads the data member QPolygonF
//      qdesigner_internal::Connection::m_arrow_head
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_get_18qdesigner_internal10Connection12m_arrow_head(
    qdesigner_internal::Connection *self) {
  return &self->m_arrow_head;
}

//  writes the data member QPolygonF
//      qdesigner_internal::Connection::m_arrow_head
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection12m_arrow_head(
    qdesigner_internal::Connection *self,
    const QPolygonF *value) {
  self->m_arrow_head = *value;
}

//  reads the data member ConnectionEdit *
//      qdesigner_internal::Connection::m_edit
extern "C" Q_DECL_EXPORT
qdesigner_internal::ConnectionEdit *ritual_get_18qdesigner_internal10Connection6m_edit(
    qdesigner_internal::Connection *self) {
  return self->m_edit;
}

//  writes the data member ConnectionEdit *
//      qdesigner_internal::Connection::m_edit
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection6m_edit(
    qdesigner_internal::Connection *self,
    qdesigner_internal::ConnectionEdit *value) {
  self->m_edit = value;
}

//  reads the data member QString
//      qdesigner_internal::Connection::m_source_label
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal10Connection14m_source_label(
    qdesigner_internal::Connection *self) {
  return new QString(self->m_source_label);
}

//  writes the data member QString
//      qdesigner_internal::Connection::m_source_label
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection14m_source_label(
    qdesigner_internal::Connection *self,
    const QString *value) {
  self->m_source_label = *value;
}

//  reads the data member QString
//      qdesigner_internal::Connection::m_target_label
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal10Connection14m_target_label(
    qdesigner_internal::Connection *self) {
  return new QString(self->m_target_label);
}

//  writes the data member QString
//      qdesigner_internal::Connection::m_target_label
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection14m_target_label(
    qdesigner_internal::Connection *self,
    const QString *value) {
  self->m_target_label = *value;
}

//  reads the data member QPixmap
//      qdesigner_internal::Connection::m_source_label_pm
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_18qdesigner_internal10Connection17m_source_label_pm(
    qdesigner_internal::Connection *self) {
  return &self->m_source_label_pm;
}

//  writes the data member QPixmap
//      qdesigner_internal::Connection::m_source_label_pm
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection17m_source_label_pm(
    qdesigner_internal::Connection *self,
    const QPixmap *value) {
  self->m_source_label_pm = *value;
}

//  reads the data member QPixmap
//      qdesigner_internal::Connection::m_target_label_pm
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_18qdesigner_internal10Connection17m_target_label_pm(
    qdesigner_internal::Connection *self) {
  return &self->m_target_label_pm;
}

//  writes the data member QPixmap
//      qdesigner_internal::Connection::m_target_label_pm
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection17m_target_label_pm(
    qdesigner_internal::Connection *self,
    const QPixmap *value) {
  self->m_target_label_pm = *value;
}

//  reads the data member QRect qdesigner_internal::Connection::m_source_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal10Connection13m_source_rect(
    qdesigner_internal::Connection *self) {
  return &self->m_source_rect;
}

//  writes the data member QRect
//      qdesigner_internal::Connection::m_source_rect
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection13m_source_rect(
    qdesigner_internal::Connection *self,
    const QRect *value) {
  self->m_source_rect = *value;
}

//  reads the data member QRect qdesigner_internal::Connection::m_target_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal10Connection13m_target_rect(
    qdesigner_internal::Connection *self) {
  return &self->m_target_rect;
}

//  writes the data member QRect
//      qdesigner_internal::Connection::m_target_rect
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection13m_target_rect(
    qdesigner_internal::Connection *self,
    const QRect *value) {
  self->m_target_rect = *value;
}

//  reads the data member bool qdesigner_internal::Connection::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal10Connection9m_visible(
    qdesigner_internal::Connection *self) {
  return self->m_visible;
}

//  writes the data member bool qdesigner_internal::Connection::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10Connection9m_visible(
    qdesigner_internal::Connection *self,
    bool value) {
  self->m_visible = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::Connection, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_Connection() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::Connection>());
}
