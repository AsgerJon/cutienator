//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qchannel.h, Qt 6.12.0. Changes made here are lost, save
//  'ritual_cute_channel_component_at', for QChannel.__getitem__, and
//  'ritual_cute_channel_reverse_iterator_at', '_minus', '_equal', '_step'
//  and '_plus', for QChannel.const_reverse_iterator, written by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qchannel.h>
#include <QtCore/qstring.h>
#include <Qt3DAnimation/qchannelcomponent.h>
#include <Qt3DAnimation/Qt3DAnimation>

//  Qt3DAnimation::QChannel::QChannel()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel *ritual_ZN13Qt3DAnimation8QChannelC1Ev() {
  return new Qt3DAnimation::QChannel();
}

//  Qt3DAnimation::QChannel::QChannel(const QString &name)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel *ritual_ZN13Qt3DAnimation8QChannelC1ERK7QString(
    const QString *name) {
  return new Qt3DAnimation::QChannel(*name);
}

//  Qt3DAnimation::QChannel::QChannel(const QChannel &a0)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel *ritual_ZN13Qt3DAnimation8QChannelC1ERKS0_(
    const Qt3DAnimation::QChannel *a0) {
  return new Qt3DAnimation::QChannel(*a0);
}

//  QChannel &Qt3DAnimation::QChannel::operator=(const QChannel &a0)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel *ritual_ZN13Qt3DAnimation8QChannelaSERKS0_(
    Qt3DAnimation::QChannel *self,
    const Qt3DAnimation::QChannel *a0) {
  return &(self->operator=(*a0));
}

//  Qt3DAnimation::QChannel::~QChannel()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannelD1Ev(Qt3DAnimation::QChannel *self) {
  delete self;
}

//  void Qt3DAnimation::QChannel::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannel7setNameERK7QString(
    Qt3DAnimation::QChannel *self,
    const QString *name) {
  self->setName(*name);
}

//  QString Qt3DAnimation::QChannel::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation8QChannel4nameEv(
    const Qt3DAnimation::QChannel *self) {
  return new QString(self->name());
}

//  void Qt3DAnimation::QChannel::setJointIndex(int jointIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannel13setJointIndexEi(
    Qt3DAnimation::QChannel *self,
    int jointIndex) {
  self->setJointIndex(jointIndex);
}

//  int Qt3DAnimation::QChannel::jointIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13Qt3DAnimation8QChannel10jointIndexEv(
    const Qt3DAnimation::QChannel *self) {
  return self->jointIndex();
}

//  int Qt3DAnimation::QChannel::channelComponentCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13Qt3DAnimation8QChannel21channelComponentCountEv(
    const Qt3DAnimation::QChannel *self) {
  return self->channelComponentCount();
}

//  void Qt3DAnimation::QChannel::appendChannelComponent(const
//      QChannelComponent &component)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannel22appendChannelComponentERKNS_17QChannelComponentE(
    Qt3DAnimation::QChannel *self,
    const Qt3DAnimation::QChannelComponent *component) {
  self->appendChannelComponent(*component);
}

//  void Qt3DAnimation::QChannel::insertChannelComponent(int index, const
//      QChannelComponent &component)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannel22insertChannelComponentEiRKNS_17QChannelComponentE(
    Qt3DAnimation::QChannel *self,
    int index,
    const Qt3DAnimation::QChannelComponent *component) {
  self->insertChannelComponent(index, *component);
}

//  void Qt3DAnimation::QChannel::removeChannelComponent(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannel22removeChannelComponentEi(
    Qt3DAnimation::QChannel *self,
    int index) {
  self->removeChannelComponent(index);
}

//  void Qt3DAnimation::QChannel::clearChannelComponents()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation8QChannel22clearChannelComponentsEv(
    Qt3DAnimation::QChannel *self) {
  self->clearChannelComponents();
}

//  const_iterator Qt3DAnimation::QChannel::begin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_iterator ritual_ZNK13Qt3DAnimation8QChannel5beginEv(
    const Qt3DAnimation::QChannel *self) {
  return self->begin();
}

//  const_iterator Qt3DAnimation::QChannel::cbegin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_iterator ritual_ZNK13Qt3DAnimation8QChannel6cbeginEv(
    const Qt3DAnimation::QChannel *self) {
  return self->cbegin();
}

//  const_iterator Qt3DAnimation::QChannel::end() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_iterator ritual_ZNK13Qt3DAnimation8QChannel3endEv(
    const Qt3DAnimation::QChannel *self) {
  return self->end();
}

//  const_iterator Qt3DAnimation::QChannel::cend() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_iterator ritual_ZNK13Qt3DAnimation8QChannel4cendEv(
    const Qt3DAnimation::QChannel *self) {
  return self->cend();
}

//  const_reverse_iterator Qt3DAnimation::QChannel::rbegin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_reverse_iterator *ritual_ZNK13Qt3DAnimation8QChannel6rbeginEv(
    const Qt3DAnimation::QChannel *self) {
  return new Qt3DAnimation::QChannel::const_reverse_iterator(self->rbegin());
}

//  const_reverse_iterator Qt3DAnimation::QChannel::crbegin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_reverse_iterator *ritual_ZNK13Qt3DAnimation8QChannel7crbeginEv(
    const Qt3DAnimation::QChannel *self) {
  return new Qt3DAnimation::QChannel::const_reverse_iterator(
      self->crbegin());
}

//  const_reverse_iterator Qt3DAnimation::QChannel::rend() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_reverse_iterator *ritual_ZNK13Qt3DAnimation8QChannel4rendEv(
    const Qt3DAnimation::QChannel *self) {
  return new Qt3DAnimation::QChannel::const_reverse_iterator(self->rend());
}

//  const_reverse_iterator Qt3DAnimation::QChannel::crend() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_reverse_iterator *ritual_ZNK13Qt3DAnimation8QChannel5crendEv(
    const Qt3DAnimation::QChannel *self) {
  return new Qt3DAnimation::QChannel::const_reverse_iterator(self->crend());
}

//  bool operator==(const QChannel &a0, const QChannel &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13Qt3DAnimationeqERKNS_8QChannelES2_(
    const Qt3DAnimation::QChannel *a0,
    const Qt3DAnimation::QChannel *a1) {
  return operator==(*a0, *a1);
}

//  bool operator!=(const QChannel &a0, const QChannel &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13Qt3DAnimationneERKNS_8QChannelES2_(
    const Qt3DAnimation::QChannel *a0,
    const Qt3DAnimation::QChannel *a1) {
  return operator!=(*a0, *a1);
}

//  a Qt3DAnimation::QChannel::const_reverse_iterator a ritual of
//      Qt3DAnimation::QChannel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QChannel__Qt3DAnimation_QChannel_const_reverse_iterator(
    Qt3DAnimation::QChannel::const_reverse_iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QChannel, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QChannel() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QChannel>());
}

//  Added by hand on 2026-12-12, for QChannel.__getitem__ and so for its
//  '__iter__' and '__reversed__': the channel component at a place, as C++
//  reads it through Qt's public 'const_iterator
//  Qt3DAnimation::QChannel::begin() const', a 'const QChannelComponent *' to
//  the first of the 'channelComponentCount()' of them, which Qt keeps one
//  after another in a QList: 'begin()[index]', copied for Python, which owns
//  the copy. Python checks the place is one from 0 up to below the count
//  before it calls this, as C++ would read past the list for any other.
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelComponent *ritual_cute_channel_component_at(
    const Qt3DAnimation::QChannel *self,
    int index) {
  return new Qt3DAnimation::QChannelComponent(self->begin()[index]);
}

//  Added by hand on 2026-12-12, for the cute class
//  QChannel.const_reverse_iterator, Python's side of Qt's
//  'Qt3DAnimation::QChannel::const_reverse_iterator', which rbegin, rend,
//  crbegin and crend give: C++'s
//  'std::reverse_iterator<const QChannelComponent *>', which stands at a
//  channel component and goes from the last to the first. Each ritual is one
//  operator C++ writes on such an iterator, on one the rituals of rbegin and
//  the like made with 'new', which the 'ritual_drop_' ritual of the iterator
//  above removes. Nothing is checked here, as in C++: Python reads no
//  further than 'crend()'.

//  reference reverse_iterator::operator[](difference_type n) const: a copy
//  of the channel component 'n' steps on from where the iterator stands,
//  which Python owns; with 0, C++'s '*it'.
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelComponent *ritual_cute_channel_reverse_iterator_at(
    const Qt3DAnimation::QChannel::const_reverse_iterator *self,
    qsizetype n) {
  return new Qt3DAnimation::QChannelComponent((*self)[n]);
}

//  difference_type operator-(const reverse_iterator &x, const
//      reverse_iterator &y): how many steps 'y' takes to stand where 'x'
//  stands.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_channel_reverse_iterator_minus(
    const Qt3DAnimation::QChannel::const_reverse_iterator *x,
    const Qt3DAnimation::QChannel::const_reverse_iterator *y) {
  return *x - *y;
}

//  bool operator==(const reverse_iterator &x, const reverse_iterator &y)
extern "C" Q_DECL_EXPORT
bool ritual_cute_channel_reverse_iterator_equal(
    const Qt3DAnimation::QChannel::const_reverse_iterator *x,
    const Qt3DAnimation::QChannel::const_reverse_iterator *y) {
  return *x == *y;
}

//  reverse_iterator &reverse_iterator::operator+=(difference_type n): 'n'
//  steps on, back with 'n' below 0, as 'operator-=(-n)'; '++' is 1, '--'
//  is -1.
extern "C" Q_DECL_EXPORT
void ritual_cute_channel_reverse_iterator_step(
    Qt3DAnimation::QChannel::const_reverse_iterator *self,
    qsizetype n) {
  *self += n;
}

//  reverse_iterator reverse_iterator::operator+(difference_type n) const:
//  a new iterator 'n' steps on, back with 'n' below 0, as 'operator-(-n)',
//  which the 'ritual_drop_' ritual above removes.
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel::const_reverse_iterator *
ritual_cute_channel_reverse_iterator_plus(
    const Qt3DAnimation::QChannel::const_reverse_iterator *self,
    qsizetype n) {
  return new Qt3DAnimation::QChannel::const_reverse_iterator(
      *self + n);
}
